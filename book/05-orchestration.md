# 第五篇　编排

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

本篇和下一篇用子命令简称。以 `run-show` 为例，完整写法是 `orca orchestration run-show --id <run_id> --json`。将占位符换成实际 Run ID，程序名按[第 4 章](02-getting-started.md#ch4)选择。

<a id="ch16"></a>

## 第 16 章　选择协作方式，比较独立会话、单向交接和受监管任务

**读者问题**　两个人各看一个缺陷，什么时候需要一个协调者收报告？

**先修**　[第 3 章](01-cognition.md#ch3)、[第 6 章](02-getting-started.md#ch6)、[第 12 章](04-workspaces.md#ch12)　｜　**类型**　原理解释

### 16.1　独立会话各自交付

两位开发者各自在自己的工作区复现缺陷，约定由谁收取测试记录。打开两个会话本身不会登记任务依赖。

### 16.2　单向交接留下入口

把后续工作交给另一个 Agent 时，交代工作区、当前提交和下一步，原会话可以到此结束。

### 16.3　需要回报时建任务

若运费与显示必须一起验收，协调者用 Run 归集两次派发的报告，并处理 Worker 中途提出的问题。

**图表、练习与验收**　画协作方式选择表，为独立审阅、移交修复和并行报价各选一行，写出谁等回信、谁接手验收。

**资料**　[内置技能的协作方式选择](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration.md)

**排查与实验**　[L03 Claude Code 与 Codex 交接后，为什么下游用了另一套约定？](field-guide.md#L03)

<a id="ch17"></a>

## 第 17 章　Coordinator 如何绑定 Run，谁能接管

**读者问题**　换一个终端查看进度，会把原协调者换掉吗？

**先修**　[第 10 章](03-architecture.md#ch10)、[第 16 章](05-orchestration.md#ch16)　｜　**类型**　技术参考

### 17.1　查看当前负责人

用 `run-current` 查本会话绑定的 Run，用 `run-show` 按 ID 查看指定 Run。保留查询前后的协调者标识。

### 17.2　辨认接管回执

`run-use` 把指定 Run 绑定到调用者，并解除调用者与其他 Run 的绑定。`previousCoordinator` 记录原协调者及其存活情况。

### 17.3　核对调用身份

Worker 无权绑定自己所属的 Run 或其祖先 Run。处理旧版绑定时，核对 `--takeover-legacy` 要求的活动协调终端。

**图表、练习与验收**　绘制两个协调会话的绑定表。在练习 Run 上分别查询与接管，只有接管一栏应出现协调者变更。

**资料**　[Run 命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts)

**排查与实验**　[L06 Worker 说发了问题，协调者为什么收不到？](field-guide.md#L06) · [L10 长任务遇到重启或额度限制，接手时从哪里恢复？](field-guide.md#L10)

<a id="ch18"></a>

## 第 18 章　从需求写出 Task 规格，约定修改范围和验收证据

**读者问题**　“满百免邮”还缺哪些决定，才能派给两位 Worker？

**先修**　[第 12 章](04-workspaces.md#ch12)、[第 16 章](05-orchestration.md#ch16)　｜　**类型**　教程

### 18.1　用设计决策树记下追问

沿 Matt 的 `grilling` 设计决策树标记未知规则，按 Addy 的 `interview-me` 一次只问一题，例如先确认恰好 100 元是否免邮。

### 18.2　把回答写成规格与计划

将门槛换算为整数分，用 9999、10000、10001 分写验收样例，再按文件归属和依赖安排实现顺序。

### 18.3　把计划分成三张任务卡

A 修改 `pricing.py`，B 修改 `display.py`，C 在含两份提交的工作区只读验收。每张卡写清可改文件和须回报的证据。

**图表、练习与验收**　填 A/B/C 分工表。读者应能仅凭三张卡找到各自的起始版本、测试入口及 C 等待的两份提交。

**资料**　[Worker 任务说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration.md) · [技能组合与一手出处](../research/03-skills.md)

**排查与实验**　[L03 Claude Code 与 Codex 交接后，为什么下游用了另一套约定？](field-guide.md#L03) · [L11 Worker 都报告完成，包裹报价为什么还是算错？](field-guide.md#L11)

<a id="ch19"></a>

## 第 19 章　Orca 是如何调度一个 Worker 的

协调者刚发出一次 `worker-start`，任务状态已经变成 `dispatched`，侧栏却还没有出现 Worker 会话。这一刻要拆成三件事分别判断：请求有没有登记，进程有没有启动，Worker 有没有回报。本章沿一次本机派发依次追这三段，每段给出可复查的证据。同一派发路径的规范图与三套状态机的说明见[第 8 章](03-architecture.md#ch8)；下面的图与规范图同一路径，只多标注证据位置和异常分支。

```mermaid
sequenceDiagram
    participant C as 协调 Agent
    participant L as Orca CLI
    participant R as Runtime RPC
    participant D as SQLite
    participant W as Worker 会话
    C->>L: worker-start，指定任务和执行位置
    L->>R: orchestration.workerStart
    R->>R: 核对调用身份与 Run 绑定
    R->>D: 创建派发，认领 Task 为 dispatched
    Note over R,D: local-worker-start.ts 第 106 行
    R->>W: 安排执行位置，准备工作区
    Note over R,W: 同文件第 151 行起
    R-->>L: 启动回执 starting 或 start_unknown
    Note over L: 未达就绪条件时 CLI 以非零码退出
    alt 启动尚未确认
        L->>R: 按回执 next 查原请求
        Note over L,R: request-show 确认后用 --retry-request 取回
    end
    W->>R: worker_done，附 Task 与 Dispatch 标识
    R->>D: 报告、结算与重放回执一并提交
    Note over R,D: send-point-to-point.ts 第 219 行
    R-->>C: 唤醒 Run，通知收件方
```

图 19-1　本机派发的证据链，标注认领、执行位置安排、就绪结算与报告提交的可复查位置。

### 19.1　协调者选定任务和工作区

派工的决定由协调者做出。协调者不是独立进程，而是担任协调角色的 Agent 会话。它按[协调循环](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/coordinator-loop.md)读取 Run 中 ready 的任务集合，决定下一项派什么、放在哪个工作区执行，并发数也一并确定。Run 保存这组任务和协调者的收件箱，Runtime 校验请求、记录派发、管理消息。自动放置、自动重试和代码集成跟踪留在编排边界之外，这一划分来自引入该模型时的上游说明，见 [PR #9925](https://github.com/stablyai/orca/pull/9925)。ready 集合怎样形成、谁决定下一次派工，见[第 20 章](05-orchestration.md#ch20)。

决定之后，协调者运行 `orca orchestration worker-start`，指定任务和执行位置。CLI 的[启动处理器](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/orchestration/workers/worker-launch-handler.ts#L97-L125)把命令转成 RPC 请求 `orchestration.workerStart`。Runtime 先在[准入层](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/runs/run-scope.ts)核对调用身份、已绑定协调者与目标 Run 是否一致，不一致时拒绝这次写请求。通过准入后，[startWorker](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/worker-start-method.ts#L66) 准备好请求内容，再按执行位置分流：本机进入 `startLocalWorker`，远程转发与复用已有终端走另外的分支。

### 19.2　Runtime 先认领，再启动

本机路径上，认领发生在准备工作区之前。[本地启动实现](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/start/local-worker-start.ts#L106-L151)第 106 行先创建派发，把 Task 认领为 `dispatched` 并保存启动状态；第 151 行才进入执行位置安排，准备工作区、交付任务说明。「任务已派发，侧栏还没有会话」因此不是异常，而是这两步之间的正常窗口：派发记录先落库，工作区准备在后。

派发记录由[派发写入](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/worker-dispatch-start.ts)落库：`tasks` 表保存工作项，`dispatch_contexts` 表保存同一任务的各次尝试，两表见[建表 SQL](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/schema/create-graph-tables-sql.ts#L152)。失败后重试仍能对准原任务，靠的就是这层分离。

认领之后，先用任务 ID 查最近一次派发：

```bash
orca orchestration dispatch-show --task "$TASK_ID" --json
```

从回执记下 Dispatch ID，后续对这次执行的查询都对准它。四个标识各管一件事：Run ID 定目标组，Task ID 定工作项，Dispatch ID 定一次尝试，Request ID 定一次写请求，用途与易犯的错见[编排调研](../research/02-orchestration.md#先分清四个标识)。

### 19.3　从回执追到完成报告

启动回执可能仍待确认。回执为 `starting` 时，运行时仍在继续交付；无法证实 Agent 已经接单的路径，运行时保留 `start_unknown`，判断依据是[就绪结算](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/start/readiness/worker-start-readiness-settlement.ts#L40)。CLI 对未达到就绪条件的回执可能以非零码退出，见[启动处理器](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/orchestration/workers/worker-launch-handler.ts#L107-L125)。

这时最忌机械重跑。一次非零退出可能对应一个尚未完成的请求，原样再发等于把同一件工作派两遍。先按回执中的 `next` 找到原请求：`request-show` 返回 `completed`，说明这次写请求已经落地，应使用 `--retry-request` 取回结果；`absent` 也不能证明没有执行过，回执可能已被清理，规则见[恢复指南](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md)。只有确认原尝试失败且原因已修正，才用原 Task 加 `--retry-of` 重试；进程消失后的完整恢复顺序见[编排调研](../research/02-orchestration.md#进程消失后的恢复顺序)。任务一直停在 `ready` 或受阻时，排查入口见 [L05](field-guide.md#L05)。

Worker 完成后发 `worker_done`，附 Task 和 Dispatch 标识。Runtime 对照发送者、Task 和 Dispatch 三者，再结算任务，这条边界由[身份竞态](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/workers/lifecycle/lifecycle-reconciliation.test.ts#L166)的回归用例守住：授权之外的报告即使先到，也不能提前释放依赖任务，验收任务 C 必须等 A、B 的报告真正落地。报告、结算与重放回执在同一事务提交，随后唤醒 Run，见[点对点发信](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/messaging/send-point-to-point.ts#L219)。提交过程中发生回滚时保住外层事务，这一行为也有[专项用例](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/messages/message-batch-atomicity.test.ts#L85)。

把这条链收拢：`dispatched` 只证明请求已登记，`starting` 与 `start_unknown` 区分启动是否被证实，`worker_done` 之后报告、结算和重放回执一起落地。侧栏有没有会话，只是工作区准备这一段的可见信号，替代不了请求登记与完成报告两段的证据。三段证据里缺哪段，就先补哪段，再决定重试、等待还是停止；并发开大之后的等待与用量权衡见 [L08](field-guide.md#L08)。

<a id="ch20"></a>

## 第 20 章　依赖图与就绪任务，谁决定下一次派工

**读者问题**　A、B 完成后，C 能立即读到两份代码吗？

**先修**　[第 13 章](04-workspaces.md#ch13)、[第 19 章](05-orchestration.md#ch19)　｜　**类型**　原理解释

### 20.1　依赖图记录任务先后

为 C 登记 A、B 两个前置任务。沿任务有向无环图（DAG）检查它何时出现在 `task-list --ready` 的结果中。

### 20.2　协调者决定下一次派工

协调者读就绪列表，核对报告、并发额度和工作位置，再发出 `worker-start`。Run 保存任务和收件箱。

### 20.3　Git 决定验收时能看到的代码

把两份改动纳入集成分支，记录集成提交，让 C 在对应工作区核对 HEAD 后再运行检查。

**图表、练习与验收**　并排画任务 DAG 和 Git 提交图。构造 C 已就绪、集成分支仅含 A 的情形，指出缺少哪份改动及其检查方法。

**资料**　[协调循环](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/coordinator-loop.md) · [包裹报价集成记录](../research/04-delivery.md)

**排查与实验**　[L05 任务一直 ready 或一直受阻，协调者下一步查什么？](field-guide.md#L05)

<a id="ch21"></a>

## 第 21 章　进度、提问、回复和收件箱的消费规则

**读者问题**　旁观脚本怎样查看 Worker 的提问，又让协调者收到原消息？

**先修**　[第 17 章](05-orchestration.md#ch17)、[第 19 章](05-orchestration.md#ch19)　｜　**类型**　操作指南

### 21.1　为提问保留消息 ID

用状态消息报告进度。需要业务判断时由 Worker 发 `ask`，保存问题及所属 Dispatch，等待协调者答复。

### 21.2　用同一条问题回复

协调者按消息 ID 执行 `reply`，把“包含等号”的决定交回发问者，使其能据此补上边界用例。

### 21.3　区分预览、消费与历史

旁观脚本用 `check --peek`。协调者处理完默认 `check` 取出的一批消息后再取下一批，事后用 `inbox --terminal run:<run_id> --full` 查协调者的邮箱。省略邮箱和 Run 选择条件会列出当前 Orca 的所有邮箱。

**图表、练习与验收**　画收件箱读取时序。在练习会话先预览再消费，对照同一消息 ID，确认原问题有回复且可在历史中找到。

**资料**　[收件箱命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts)

**排查与实验**　[L06 Worker 说发了问题，协调者为什么收不到？](field-guide.md#L06)

<a id="ch22"></a>

## 第 22 章　决策门、权限请求和人工介入

**读者问题**　负责人回答“拒绝发布”后，谁负责让发布停下来？

**先修**　[第 20 章](05-orchestration.md#ch20)、[第 21 章](05-orchestration.md#ch21)　｜　**类型**　原理解释

### 22.1　识别工具权限请求

遇到写文件或运行命令的批准提示，先核对发起工具、目标与所需权限，由相应 Agent 的权限流程处理。

### 22.2　追踪仍在等待的门

为任务设置两个决策门。从上游测试观察只回答其中一个、两个都回答但前置任务未完成时的状态。

### 22.3　把人的答复落实为派工决定

协调者读取答案的业务含义，遇到拒绝发布便停止发布派工，记录需要谁补充证据及何时重新评审。

**图表、练习与验收**　填写门、答案、依赖与下一步动作表。用两门用例验证何时仍阻塞，再解释为什么收到拒绝后应暂停发布。

**资料**　[决策门状态用例](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/decision-gates/decision-gate-resolution.test.ts)

**排查与实验**　[L05 任务一直 ready 或一直受阻，协调者下一步查什么？](field-guide.md#L05) · [L06 Worker 说发了问题，协调者为什么收不到？](field-guide.md#L06)

<a id="ch23"></a>

## 第 23 章　读懂 `worker_done`，汇总多个分支并验证集成结果

**读者问题**　两个 `worker_done` 都报成功，哪份证据说明报价真的修好了？

**先修**　[第 7 章](02-getting-started.md#ch7)、[第 19 章](05-orchestration.md#ch19)、[第 20 章](05-orchestration.md#ch20)　｜　**类型**　教程

### 23.1　读懂报告的 outcome

核对报告的 Task、Dispatch 和执行者。检查任务可以成功交付一份列有失败用例的报告，逐项读出其发现。

### 23.2　在集成工作区核对改动

收齐 A、B 的提交号，检查各自的文件差异，再把两份提交纳入同一集成分支，记下待验收的 HEAD。

### 23.3　由 C 重跑用户入口

在该 HEAD 运行完整测试，并以 10000 分调用 `order.py`，将实际运费和总价与规格里的两位小数比对。

**图表、练习与验收**　填报告与集成结果对照表。只纳入 A 时记录显示差异，纳入 A、B 后核对 13 项测试及 `shipping=0.00 total=100.00`。

**资料**　[完成报告与结算](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/worker-teardown.md) · [集成实验记录](../research/04-delivery.md)

**排查与实验**　[L09 两个分支各自通过，为什么合并后还是失败？](field-guide.md#L09) · [L11 Worker 都报告完成，包裹报价为什么还是算错？](field-guide.md#L11)
