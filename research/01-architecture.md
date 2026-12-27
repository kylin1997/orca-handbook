# Orca 架构研究：从一条启动命令追到持久状态

**适用版本**　Orca v1.4.323，提交 `d0ea8932dcc6`，2026-12-26 核对。[版本与验证范围](README.md)

协调者刚让 Codex 修改运费，侧栏还没出现会话，任务却已显示 `dispatched`。此时再派一次工，可能产生两份修改。要判断发生了什么，先把“任务已经被认领”“执行环境已经创建”“Agent 开始处理”拆开看。

## 一次本机派工经过哪些组件

图中跟踪已绑定 Run、已有 Task、创建本地 Worker 的路径。远程转发和复用已有终端另有分支。箭头表示调用顺序，图中的两个数据库动作发生在不同阶段。

```mermaid
sequenceDiagram
    participant C as 协调 Agent
    participant L as Orca CLI
    participant R as Runtime RPC
    participant D as SQLite
    participant W as Worker 会话
    C->>L: worker-start，指定任务和执行位置
    L->>R: orchestration.workerStart
    R->>R: 检查调用者、Run 和任务
    R->>D: 认领 Task，保存 Dispatch 和启动状态
    R->>W: 准备工作区，交付任务说明
    R-->>L: 启动回执，可能仍待确认
    W->>R: worker_done，附任务和派发标识
    R->>D: 写入报告、结算与重放回执
    R-->>C: 提交后通知收件方
```

桌面端和 CLI 提供两条观察路径。桌面端的 preload 通过 `contextBridge` 暴露 API。CLI 自己解析命令并调用 Runtime 的 RPC 方法。排查 CLI 派工失败时，先定位 RPC 边界，比从侧栏组件反查更直接。[preload](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/preload/index.ts) · [CLI 入口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/index.ts) · [启动处理器](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/orchestration/workers/worker-launch-handler.ts#L97-L125)

## 源码地图

| 要回答的问题 | 应读的入口 | 关键判断 |
| --- | --- | --- |
| 谁决定启动哪位 Worker | [协调循环](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/coordinator-loop.md) | 协调者读取 ready 集合并决定派工 |
| 谁允许这个调用者写入 | [run-scope.ts](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/runs/run-scope.ts) | 调用身份、已绑定协调者和目标 Run 是否一致 |
| 本地启动在哪里分流 | [startWorker](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/worker-start-method.ts#L66) | 准备请求后选择执行路径。本机进入 `startLocalWorker` |
| 认领与创建会话谁先发生 | [本地启动](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/start/local-worker-start.ts#L106-L151) | 第 106 行创建派发，第 151 行进入执行位置安排 |
| 重试为什么仍能找到原任务 | [派发写入](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/worker-dispatch-start.ts) · [数据表](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/schema/create-graph-tables-sql.ts#L152) | `tasks` 保存工作项，`dispatch_contexts` 保存各次尝试 |
| 通知能否先于结算到达 | [点对点发信](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/messaging/send-point-to-point.ts#L219) | 对这条完成报告路径，邮件、结算和重放回执一起提交，随后唤醒 Run |

## 三类容易混淆的状态

**任务进度。** `ready` 表示任务具备派发条件。普通首次派发会将其认领为 `dispatched`。这时还可能在准备新工作区。用任务 ID 查最近一次派发，记下 Dispatch ID，后续查询都对准这次尝试。

**启动证据。** 支持首轮观测的路径如果无法证实 Agent 已经接单，运行时可能保留 `start_unknown`。返回 `starting` 时，运行时仍可能继续交付。CLI 对未达到就绪条件的回执可能以非零码退出。机械地对所有非零退出重跑原命令，会把一个尚未完成的请求当成新的工作。[就绪判断](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/start/readiness/worker-start-readiness-settlement.ts#L40) · [CLI 退出码](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/orchestration/workers/worker-launch-handler.ts#L107-L125)

**代码交付。** 收到报告后分别查分支提交、未提交改动和集成结果。父子工作区描述侧栏关系。新建 Worker 的默认起点取仓库基准，若依赖某个上游提交，要先让该提交可见并显式选择起点。查看回执的 `baseRef`，再用 `git rev-parse HEAD` 确认实际起始版本。[启动参数](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-worker-specs.ts#L57)

## 把观察结果带回工程现场

在原协调会话中查一次任务。以下 Bash 示例假设已从真实回执设置 `TASK_ID` 与 `DISPATCH_ID`。下例以 `orca` 为程序名，运行前按[终端选择规则](../book/02-getting-started.md#ch4)替换。Linux 外部终端通常用 `orca-ide`。涉及多个主机时要先确认命令指向拥有 Run 的运行时。

```bash
orca orchestration dispatch-show --task "$TASK_ID" --json
orca orchestration worker-show --dispatch "$DISPATCH_ID" --json
orca orchestration worker-read --dispatch "$DISPATCH_ID" --limit 30
```

若能看到派发但启动状态不确定，先保留原请求标识，按回执中的 `next` 恢复。若已收到 Worker 报告而当前分支没有改动，先对照工作区路径与提交。两条排查路线分别见[编排机制](02-orchestration.md)和[交付实验](04-delivery.md)。以上命令依据[同版 Worker 命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-worker-specs.ts#L74-L96)整理，桌面会话实测待补。
