# 第六篇　工程治理

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch24"></a>

## 第 24 章　从任务、派发、消息和提交还原执行过程

**读者问题**　怎样证明某份测试报告对应哪次尝试和哪份代码？

**先修**　[第 19 章](05-orchestration.md#ch19)、[第 21 章](05-orchestration.md#ch21)、[第 23 章](05-orchestration.md#ch23)　｜　**类型**　操作指南

### 24.1　定位 Run 和 Task

先用 `run-show` 核对目标与协调者，再按 Task ID 读取工作项，保留最初的规格和验收条件。

### 24.2　找回派发与消息

用 `dispatch-show` 按任务取得最近一次尝试，再用 `worker-show` 和收件箱历史核对 Dispatch ID、工作区与报告。

### 24.3　把报告对应到提交

在报告注明的工作区检查 Git 历史与差异，用提交号、测试输入与输出复原现场。缺失的时间点单列待查。

**图表、练习与验收**　做一张含 Run、Task、Dispatch、消息 ID 与提交号的时间表。任选一次报告，沿标识找回实际检查的文件版本。

**资料**　[编排查询和消息规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts) · [四类标识的用途](../research/02-orchestration.md)

**排查与实验**　[L07 Worker 消失或启动超时，直接重派会重复执行吗？](field-guide.md#L07)

<a id="ch25"></a>

## 第 25 章　超时、失联、重试和熔断

**读者问题**　启动请求超时，怎样判断该找回回执还是新开一次尝试？

**先修**　[第 19 章](05-orchestration.md#ch19)、[第 24 章](06-governance.md#ch24)　｜　**类型**　操作指南

### 25.1　先找原请求

在原调用身份下用 `request-show --request <request_id>` 查回执。配对服务器上的 Worker 要加 `--on <server>`。若为 `pending`，先等仍在运行的原命令。`completed` 时按回执用原参数和 `--retry-request` 取回结果。`absent` 仍须核实是否已有派发。

### 25.2　查清原执行者的去向

用 `worker-show` 核对 Dispatch 和进程证据。`lost` 或 `unverifiable` 时保留工作区，暂停自动恢复，查明原进程能否继续写入。

### 25.3　在原任务上重试

未取消、未熔断且已排除故障时，才用 `--retry-of` 指向最新失败派发。同一链三次启动失败后停止重试，Worker 自报失败不计入。熔断后，只有用户明确要求重试或改派，当前协调者才可核查所有旧尝试，重开原 Task 并发起新一轮。此时不能再用熔断派发的 `--retry-of`。

**图表、练习与验收**　在恢复决策表填入“回执丢失、进程未知、普通失败、已熔断”四例，为每例给出查询证据，标明哪例可创建新 Dispatch。

**资料**　[回执查询](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts#L223-L233) · [重试与熔断规则](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md)

**排查与实验**　[L07 Worker 消失或启动超时，直接重派会重复执行吗？](field-guide.md#L07)

<a id="ch26"></a>

## 第 26 章　停止、释放、保留与清理的区别

**读者问题**　任务已经结算，能关闭会话并删除工作区了吗？

**先修**　[第 15 章](04-workspaces.md#ch15)、[第 24 章](06-governance.md#ch24)、[第 25 章](06-governance.md#ch25)　｜　**类型**　操作指南

### 26.1　区分停止与隔离

`worker-stop` 的回执可能是 `stop_unknown`。`worker-abandon` 隔离本次派发，原进程可能继续写文件，之后也无法再用 `worker-stop` 停止它。只有明确要求放弃派发时才使用，不能拿它替代取消。

### 26.2　选择释放或保留会话

核对已结算 Worker 的归属和存活情况。需要继续检查的会话用 `worker-keep-open` 保留，释放时读取 `worker-release` 回执。

### 26.3　核对工作区内容再清理

丢弃已取消任务的草稿前，确认用户明确要求丢弃，核准主机、任务、派发、专用工作区和分支。核对未提交文件与未集成的提交。移除前再次确认 Worker 和辅助进程均已退出，工作区和分支无人占用。缺证据就保留，删分支需另有明确指示。

**图表、练习与验收**　给已结算、会话已关闭、进程已退出三种现场填资源表。每行列出存活证据、须保留的文件和有依据的下一步。

**资料**　[Worker 生命周期与清理](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/worker-teardown.md) · [丢弃草稿的条件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md#L105-L120)

**排查与实验**　[L07 Worker 消失或启动超时，直接重派会重复执行吗？](field-guide.md#L07)

<a id="ch27"></a>

## 第 27 章　治理与安全：信任、权限、隐私、备份与审计

**读者问题**　允许 Agent 使用仓库后，它在哪台机器、以谁的权限运行？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 14 章](04-workspaces.md#ch14)、[第 22 章](05-orchestration.md#ch22)　｜　**类型**　操作指南

### 27.1　先审查仓库会执行什么

在同意信任前检查仓库的设置脚本和工作区准备步骤，记下它们何时运行、会访问哪些项目目录。

### 27.2　按执行主机核对 Agent 权限

先定位工作区所在主机，再查该 Agent 的信任记录和命令审批设置。首轮演练记录实际出现的提示。

### 27.3　限定凭据的作用范围

盘点运行这项任务用到的账号与凭据来源。交接时记录用途、执行主机和授权范围，报告中隐去令牌值。

### 27.4　隐私与数据最小化

盘点一次任务会离开宿主的数据：发给模型提供者的代码与提示、用量上报字段、报告里的凭据。报告隐去令牌值，用量数据按[第 28 章](06-governance.md#ch28)的口径记录来源与缺测。具体上报范围以官方源核验为准（待核验）。

### 27.5　备份与可恢复性

清理前先确认 Git 历史已保存可复查的提交，工作区草稿按[第 26 章](06-governance.md#ch26)核准后再丢弃。进程与界面现场的恢复见[第 11 章](03-architecture.md#ch11)，在途派发的恢复见[第 25 章](06-governance.md#ch25)。备份的本质是可恢复的证据，不是额外副本。

### 27.6　审计与治理检查点（编者归纳）

把分散的治理机制收拢成一份可勾选检查点：信任审查（27.1）、权限审批（27.2 与[第 22 章](05-orchestration.md#ch22)）、凭据限定（27.3）、决策门（[第 22 章](05-orchestration.md#ch22)）、清理核准（[第 26 章](06-governance.md#ch26)）。这是编者基于官方机制归纳的检查框架，不是 Orca 官方术语；审计历史用 inbox 与派发查询还原（[第 24 章](06-governance.md#ch24)）。

**图表、练习与验收**　绘制仓库、执行主机、Agent 账号的权限表。选一项测试操作，指出由谁批准以及哪段日志可供复核。

**资料**　[执行主机上的工作区信任](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/agent-launch/trust/execution-host-workspace-trust.ts)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch28"></a>

## 第 28 章　量化交付时间、模型用量、人工介入和返工

**读者问题**　两名 Worker 并行处理报价，怎样核算实际花费和返工？

**先修**　[第 23 章](05-orchestration.md#ch23)、[第 24 章](06-governance.md#ch24)　｜　**类型**　操作指南

### 28.1　固定计时起止与比较基线

串行与并行都从同一故障提交开始，以同一用户入口通过验收为终点，分别记录经过时间和人工投入。

### 28.2　按尝试记录模型用量

为每次尝试保留模型、用量来源和可取得的 token 字段。拿不到的数据记缺失，换算金额时注明适用价格。

### 28.3　把等待与返工归因

按时间表标记等待答复、补测、集成修复和复核。记录失败尝试与重复次数，使读者能复算每次交付的投入。

**图表、练习与验收**　建立串行与并行对照表。用包裹练习填入已知验收结果，把未经模型运行的用量留作缺测，列出实测还需收集的记录。

**资料**　[Agent 用量字段](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/usage/reporting/token-usage/agent-token-usage.ts) · [实验环境与缺测项](../research/04-delivery.md)

**排查与实验**　[L02 拆开之后等得更久，这项工作适合几个 Agent？](field-guide.md#L02) · [L08 并发开大后，为什么验收更慢、用量更高？](field-guide.md#L08)
