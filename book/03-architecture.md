# 第三篇　架构

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch8"></a>

## 第 8 章　技术架构深潜：数据流、状态机、所有权与故障域

派单发出后，协调者凭什么确认它被登记、被执行、被结算？失败时依据什么决定重试、等待还是放弃？本章先铺开官方给出的整体架构，再沿数据流、所有权、状态机、故障域四层深潜调度核心，看这两个问题在每一层各得到什么保障。

官方[架构文档](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/ARCHITECTURE.md)用一句话概括整体：runtime 拥有一台机器上的项目、工作区、终端和 Agent，应答同一套 RPC 协议；桌面应用和无头服务器 `orcad` 都宿主 runtime，其余一切（CLI、手机、其他电脑）都是客户端。这份文档面向贡献者，按官方定义口径引用，图 8-1 据此改编。

```mermaid
flowchart LR
    subgraph clients["客户端"]
        ui["桌面界面"]
        cli["CLI：orca"]
        ph["手机应用"]
    end
    subgraph desktop["桌面机"]
        main["Electron 主进程（宿主 runtime）"]
        daemon["终端守护进程"]
        ptyh["orca-terminal-host<br/>Rust PTY 宿主"]
    end
    subgraph remote["远程机：服务器、SSH 主机或 WSL"]
        orcad["orcad（同一 runtime，无 Electron）"]
        rdaemon["终端守护进程与 PTY 宿主"]
    end
    relay["Orca Relay 云端中继"]
    ui -- "Electron IPC" --> main
    cli -- "Unix 套接字或命名管道" --> main
    cli -- "WebSocket" --> orcad
    ph -- "WebSocket（局域网）" --> main
    ph -- "WebSocket" --> relay
    main -- "WebSocket（直连或 SSH / WSL 隧道）" --> orcad
    main -- "套接字" --> daemon
    daemon -- "套接字" --> ptyh
    orcad --> rdaemon
    main -. "出站 WebSocket" .-> relay
    orcad -. "出站 WebSocket" .-> relay
```

图 8-1　Orca 整体架构，按官方架构文档改编。runtime 拥有一台机器上的项目、工作区、终端与 Agent；桌面与 `orcad` 都宿主 runtime，其余都是客户端。

手册聚焦 CLI 与桌面到 runtime 的主干，手机与 Relay 只在这张总览出现。本章深潜的是 runtime 中的编排子系统。

### 8.1　数据流：组件分工与一次派发的路径

两个名字先分清。协调者不是独立进程，而是担任协调角色的 Agent 会话，调度决策在会话内完成，依据是[协调循环](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/coordinator-loop.md)；`CoordinatorRuntime` 是终端宿主能力的抽象，不是 RPC 服务的整体，两者见[协调者合同](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/coordinator/coordinator-runtime-contract.ts)。图 8-2 是一次本机派发的规范时序，前提是已绑定 Run、已有 Task、本机新建；远程转发与复用已有终端另有分支，见[第 19 章](05-orchestration.md#ch19)。

```mermaid
sequenceDiagram
    participant C as 协调 Agent
    participant L as Orca CLI
    participant R as Runtime RPC
    participant D as SQLite
    participant W as Worker 会话
    C->>L: worker-start，指定任务和执行位置
    L->>R: orchestration.workerStart
    R->>R: 准入层核对调用身份与 Run 绑定
    R->>D: claimTaskForStart 认领，createStartingWorkerDispatch 建档
    R->>W: placeWorkerAgent 准备工作区，交付任务说明
    R-->>L: 启动回执，可能仍待确认
    W->>R: worker_done，附 Task 与 Dispatch 标识
    R->>D: settleWorkerReport 结算，updateTaskStatus 更新任务
    R-->>C: 提交后通知收件方
```

图 8-2　一次本机派发的规范时序。第 19 章在这张图上标注证据位置与异常分支，不重画。

路径上五个函数各管一段：[claimTaskForStart](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/tasks/task-start-claim.ts) 认领、[createStartingWorkerDispatch](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/worker-dispatch-start.ts) 建档、[placeWorkerAgent](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/start/placement/worker-start-agent-placement.ts) 安排执行位置、[settleWorkerReport](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/dispatch-context/worker-report-settlement.ts) 结算、[updateTaskStatus](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/tasks/task-status-transition.ts#L17) 更新任务。准入层核对调用身份、已绑定协调者与目标 Run 是否一致，见[Run 作用域检查](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/runs/run-scope.ts)。

### 8.2　所有权模型：四类标识与状态归属

```mermaid
flowchart LR
    R["Run ID"] --> RT["runs 表：任务组、协调者与收件箱"]
    T["Task ID"] --> TT["tasks 表：工作项与依赖"]
    D["Dispatch ID"] --> DT["dispatch_contexts 表：同一任务的各次尝试"]
    Q["Request ID<br/>caller_fingerprint＋request_id"] --> MT["mutation_receipts 表：写请求回执"]
    DT --> WD["worker_dispatches：一次尝试的启动状态"]
    DT --> WT["worker_terminal_resources：一次尝试的终端资源归属"]
```

图 8-3　四类标识的归属，见[任务图建表 SQL](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/schema/create-graph-tables-sql.ts#L152) 与[核心建表 SQL](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/schema/create-core-tables-sql.ts#L107)。

状态由 Runtime 持久化在 SQLite，客户端没有本地副本，一切观察都走只读查询：`run-show`、`dispatch-show`、`worker-show`。一次尝试在两张附属表各有一行，用派发标识关联；派发上下文的五值与尝试的九值是两套状态，不可混用。Request ID 的二元组就是 mutation_receipts 的主键，网络超时后凭它用 `--retry-request` 取回原请求的结果，而不是再发一次，见[第 19 章](05-orchestration.md#ch19)。

### 8.3　状态机：三套状态联动

```mermaid
flowchart TD
    T["TaskStatus　任务（六值）<br/>pending · ready · dispatched · completed · failed · blocked"]
    D["DispatchStatus　派发上下文（五值）<br/>pending · dispatched · completed · failed · circuit_broken"]
    W["WorkerDispatchState　单次尝试（九值）<br/>starting · ready · start_unknown · failed · succeeded<br/>stopping · stop_unknown · stopped · abandoned"]
    T -- "认领：Task ready → dispatched，同时登记派发" --> D
    W -- "worker_done：对照发送者与标识后结算" --> D
    D -- "结算后更新任务状态" --> T
    D -- "同一重试链连续三次启动失败 → circuit_broken" --> D
```

图 8-4　三套状态机与三个联动时刻。

三套状态机都没有 claimed：认领是启动流程里的保留校验，不是独立状态。`start_unknown` 表示无法证实 Agent 已接单，不等于失败；对它机械重跑会把尚未完成的请求当成新工作，处理办法见[第 19 章](05-orchestration.md#ch19)。`circuit_broken` 由 8.4 的熔断写入。

### 8.4　故障域：隔离协同与恢复分层

| 机制 | 作用 | 关键约束 |
| --- | --- | --- |
| worktree | 每次尝试独立工作区 | 新建模式默认从仓库基准分支起点 |
| 收件箱 | 协调者与 Worker 的消息边界 | ask 关联 Dispatch，reply 按消息 ID；旁观用 `check --peek` |
| 决策门 | 把「是否允许下一步」记录在任务上 | 重复答案可重放，相反答案得到 `answer_conflict` |
| 嵌套深度 | 限制递归派发 | [默认上限 4](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/orchestration/workers/nested-worker-depth.ts#L9)，达到后不能再派子 Worker |
| consumer_generation 围栏 | 换绑协调者后隔离旧会话 | 只在重绑或解绑时递增，旧代消息不再计数 |
| retry-of | 重试对准原任务 | 仅限已确认失败且原因已修正的尝试 |
| 熔断 | 停住失控的重试链 | 同一链连续三次启动失败触发，Worker 自报失败不计入 |
| abandon | 隔离派发权 | 不保证杀进程 |

恢复按层走：进程与界面现场见[第 11 章](03-architecture.md#ch11)，在途派发的恢复顺序见[第 25 章](06-governance.md#ch25)，停止与清理见[第 26 章](06-governance.md#ch26)。Worker 消失后直接重派是否会重复执行，判断入口见 [L07](field-guide.md#L07)，依据是[恢复指南](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md)。

收拢到开篇的两个问题。可追踪靠数据流与所有权：每步落库，四类标识各归其表，三个只读命令随时复查。可恢复靠状态机：三套状态都持久化，`start_unknown` 与 `stop_unknown` 把「不知道」如实记下，而不是猜成成功或失败。谁兜底靠故障域：八项机制把失败圈在单次尝试内，恢复分层各章衔接。

<a id="ch9"></a>

## 第 9 章　CLI 请求怎样到达 Runtime

图 8-1 的总览里 CLI 只是客户端之一。把这条最常用的主干走细之前，先交代 Electron 的最小背景：`orca` 命令运行在自己的 Node 进程里，不在桌面应用内；桌面应用的 Electron 主进程宿主 runtime，界面经 Electron IPC 与主进程通信，而 CLI 与主进程不共享任何进程内状态，两边唯一的接触点是用户数据目录里的一份元数据文件和一条本地连接。本章沿这条主干回答两个问题：一条命令行输入怎样变成一次 RPC 调用；报错时依据什么判断错在参数、传输还是 Runtime 的拒绝。

### 9.1　从一条命令到一次 RPC 调用

图 9-1 是一次本机请求的完整路径，前提是本机默认 profile 的 Runtime 已在运行。

```mermaid
sequenceDiagram
    participant T as 用户终端
    participant CLI as orca CLI 进程
    participant F as orca-runtime.json
    participant R as Runtime RPC 服务端
    T->>CLI: 输入命令行
    CLI->>CLI: parseArgs 解析，validateCommandAndFlags 校验
    CLI->>F: readMetadata 读取用户数据目录
    F-->>CLI: runtimeId、pid、transports、authToken
    CLI->>CLI: findTransport 选 Unix 套接字或命名管道
    CLI->>R: 建立连接，发送 JSON 帧
    R->>R: parseAndAuth 校验帧与令牌
    R->>R: dispatcher.dispatch 分派到方法
    R-->>CLI: 响应帧 ok:true 带 result，或 ok:false 带 error
    CLI-->>T: 输出结果或按 code 报错
```

图 9-1　一次本机 CLI 请求的完整路径，函数名均出自同版源码。

第一段在 CLI 进程内完成，不发出任何请求。命令入口分派到 [runCliMain](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/cli-main.ts#L87-L122)，先解析参数再 [校验命令与选项](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/arguments/args.ts#L231)；顺序有意为之，参数错误先报出，不被「连不上 Runtime」的连接错误掩盖。校验通过后才把参数交给命令处理逻辑，由它通过 `RuntimeClient` 发起请求。

第二段找端点。CLI 从用户数据目录读取 [orca-runtime.json](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/remote-runtime/bootstrap/runtime-bootstrap.ts#L42)：macOS 默认在 `~/Library/Application Support/orca`，Linux 在 `~/.config/orca`，Windows 在 `%APPDATA%\orca`，可用 `ORCA_USER_DATA_PATH` 覆盖（[默认路径](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/profile/metadata.ts#L72-L102)）。这份文件由 Runtime 服务端自己[发布](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/server/runtime-metadata.ts#L10)，以 0600 权限写入，记录 runtimeId、pid、可用传输与 authToken。CLI 只接受 Unix 套接字与 Windows 命名管道两种本地传输；[套接字目录不属于当前用户私有时拒绝发送](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/connection/transport.ts#L62-L70)，authToken 不发给可能被植入的监听者。

第三段是一次 RPC 往返。[sendRequest](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/connection/transport.ts#L30) 建立连接，发出一帧换行分隔的 JSON，含请求 id、authToken、method 与 params，单帧[上限 1 MiB](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/remote-runtime/rpc/local-runtime-rpc-limits.ts#L1)。服务端 [parseAndAuth](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/server/runtime-rpc-request-admission.ts#L159-L182) 校验 JSON 与 authToken，通过后经 dispatcher 分派到对应方法，按[响应信封](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/remote-runtime/rpc/runtime-rpc-envelope.ts#L64-L84)返回 `ok: true` 带 result，或 `ok: false` 带 error。authToken 校验是 CLI 侧唯一的安全边界，见 [runtime-rpc.ts 头注释](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/server/runtime-rpc.ts#L1)。

### 9.2　用响应定位失败位置

三层失败各有一套 code 和一处可复核的证据：

| 失败层 | 谁判定 | 典型 code 与现象 | 排查起点 |
| --- | --- | --- | --- |
| 参数校验 | CLI 进程，请求未发出 | `invalid_argument`：Unknown command、Missing subcommand、参数与 flag 冲突 | 核对命令拼写与 `--help`；改对后重跑，请求从未发出 |
| 端点与传输 | CLI 进程，请求未送达或未应答 | `runtime_unavailable`：metadata 读不到或不完整、Orca is not running、重启中、连接被拒、在途 runtimeId 变化；`runtime_access_denied`：EACCES/EPERM；`runtime_timeout`：等不到应答 | 先 `status --json` 确认 Runtime 存活与 profile（[L01](field-guide.md#L01)）；权限被拒先退出沙箱重试，不要重启 Orca |
| RPC 拒绝 | Runtime 服务端失败帧 | `bad_request`、`unauthorized`、`request_too_large`、`runtime_busy`，方法自身错误如 `selector_not_found` | 按回执的 code 与 message 对照命令参数；写入类请求凭错误里附的 request ID 重放，见[第 19 章](05-orchestration.md#ch19) |

最需要区分的是超时。`runtime_timeout` 的 data 里 `requestSent: false` 表示请求从未写出，可以安全重试；没有这个标记，请求可能已到达 Runtime 并已生效，机械重跑会产生新工作（[requestWritten 的区分](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/connection/transport.ts#L78-L95) 与 [isRequestUnsent](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/connection/client-error-recovery.ts#L39-L45)）。「Orca is not running」的依据是元数据里的 pid 已不存活；重启期间 CLI 会等重启标记宣告结束后自动重试一次（[本地请求发送](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/connection/local-runtime-send.ts#L42-L137)）。除 plugin 子命令的稳定契约外，失败一律以退出码 1 结束（[退出码](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/output/cli-exit-code.ts#L10-L13)）。

收拢到开篇的问题：参数层改命令重跑，传输层查端点与进程存活，RPC 层看回执 code 与 message——每层各有一处可复核的证据，不需要靠猜。运行中 Orca 重启后哪些现场还在，见[第 11 章](03-architecture.md#ch11)。

<a id="ch10"></a>

## 第 10 章　终端、结构化会话与 Agent 身份

**读者问题**　同一种 Agent 出现在不同界面时，如何辨认调用来自哪个会话？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 9 章](03-architecture.md#ch9)，能区分终端标签和其中的进程　｜　**类型**　技术参考

### 10.1　终端会话通过伪终端运行 CLI

终端会话承载 CLI 进程的输入与输出，部分 Chat UI 会话也由终端支持。

### 10.2　结构化会话由 Agent 集成提供

支持结构化聊天的 Agent 在符合条件的本机或配对服务器会话中提供结构化界面，SSH 和 WSL 会话仍使用终端。

### 10.3　查看 Orca 解析出的会话身份

当 Orca 能识别命令来自受管会话时，`orca status --json` 返回 `caller.orcaSessionId`。

**图表、练习与验收**　对照终端和结构化会话表，从 Orca 内外分别取状态输出，能指出已解析的会话 ID 或 `caller` 缺失。

**资料**　[Chat 与 CLI 模式](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/agents/native-chat.mdx) · [状态命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/core.ts)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch11"></a>

## 第 11 章　退出和重启后，哪些状态还能恢复

**读者问题**　重开 Orca 后见到旧输出，怎样知道原来的进程还在运行？

**先修**　[第 10 章](03-architecture.md#ch10)，理解进程和终端滚动缓冲区　｜　**类型**　原理解释

### 11.1　重新显示布局与现场输出

Orca 重启时可以恢复工作区、分栏、焦点和已保存的终端输出。

### 11.2　守护进程存活才可重新附着

对于由后台守护进程托管的本地终端，常规退出后仍可附着到存活的进程。

### 11.3　主机重启与彻底退出

主机重启结束本地进程，**Quit Completely** 会在退出前关闭本地终端会话。

**图表、练习与验收**　按退出方式填写布局、旧输出和进程表，用测试进程的 PID 与持续输出判断是否附着到原进程。

**资料**　[官方会话恢复说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/session-restore.mdx)

**排查与实验**　[L10 长任务遇到重启或额度限制，接手时从哪里恢复？](field-guide.md#L10)
