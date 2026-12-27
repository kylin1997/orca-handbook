# 工程问题库

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

编排命令省略了 `orca orchestration` 前缀。例如 `check --peek` 的完整写法是 `orca orchestration check --peek`。程序名按[第 4 章](02-getting-started.md#ch4)选择。

按症状选择条目，先查现场，再按对应章节和实验复核。[实验矩阵](../labs/README.md#实验矩阵)中的桌面和模型场景待实测。已复现的本地包裹报价练习见 [L11](#L11)，模拟终端事件及数据库的专项测试见[验证记录](../research/VERIFICATION.md)。

<a id="L01"></a>

## L01　桌面已打开，为什么 CLI 或 Agent 还是连不上？

**行动**　按[第 4 章](02-getting-started.md#ch4)选择 CLI，再运行 `status --json`。Linux 外部终端通常用 `orca-ide status --json`。确认桌面与 CLI 版本、目标 Runtime，再从已有仓库建工作区，核对会话目录、Agent 账号和权限。先做一次可回退的改动，审查 Diff 和测试结果后本地提交。

**证据**　分别保存脱敏的 CLI 回执、会话运行主机与工作区路径、权限提示和提交号。哪一步缺少证据，就沿该环节查连接或启动。实机待验证。[验证步骤](../research/VERIFICATION.md#后续实测)

**章节**　[第 4 章](02-getting-started.md#ch4) · [第 5 章](02-getting-started.md#ch5) · [第 6 章](02-getting-started.md#ch6) · [第 7 章](02-getting-started.md#ch7) · [第 8 章](03-architecture.md#ch8) · [第 9 章](03-architecture.md#ch9) · [第 10 章](03-architecture.md#ch10) · [第 27 章](06-governance.md#ch27)

<a id="L02"></a>

## L02　拆开之后等得更久，这项工作适合几个 Agent？

**行动**　先看需求是否还有悬而未决的共同接口，能否独立验收。用同一基准提交、规格和验收集各跑一次单 Agent 与多 Agent，再重复试验。若要挑选两份独立实现，先定验收标准，再按测试、改动范围与维护成本择一。

**证据**　以首次满足同一验收标准为终点，记录总耗时、模型用量、人工介入和返工轮次，累计协调与集成等待。对比待实测。[实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 1 章](01-cognition.md#ch1) · [第 2 章](01-cognition.md#ch2) · [第 3 章](01-cognition.md#ch3) · [第 28 章](06-governance.md#ch28) · [第 41 章](09-practice.md#ch41)

<a id="L03"></a>

## L03　Claude Code 与 Codex 交接后，为什么下游用了另一套约定？

**行动**　把接口、可改文件、负面用例和验收命令写进同一份规格。仅需移交现场时，给接手人提交号与复查入口。需要协调者跟踪产物和阻塞时，用受监管任务保存报告。可用包裹报价的 A、B 分工演练。

**证据**　比较两份报告与各自 Diff，复查接口、修改范围、验收命令及结果。双模型分工待实测。[实验矩阵](../labs/README.md#实验矩阵) · [包裹报价规格](../research/04-delivery.md#先定义用户收到的结果)

**章节**　[第 16 章](05-orchestration.md#ch16) · [第 18 章](05-orchestration.md#ch18)

<a id="L04"></a>

## L04　子工作区为什么缺少上游改动，端口和测试数据怎么又串了？

**行动**　分别用 `git rev-parse HEAD` 和 `git status --short` 查父子工作区的当前提交和未提交改动。起始引用要查创建记录，当前 HEAD 可能已经移动。用 `git merge-base --is-ancestor <上游提交> HEAD` 检查子分支是否包含该提交。检查 `orca.yaml` 和 `.worktreeinclude` 的实际结果，逐项核对依赖、缓存、端口与测试库地址。

**证据**　记录每个工作区的起点、共享路径和运行资源，用两个测试进程验证各自读写的数据。Git 起点可用包裹报价复查，资源隔离组合待实测。[交付实验](../research/04-delivery.md#本机复现结果) · [实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 12 章](04-workspaces.md#ch12) · [第 13 章](04-workspaces.md#ch13) · [第 14 章](04-workspaces.md#ch14) · [第 15 章](04-workspaces.md#ch15)

<a id="L05"></a>

## L05　任务一直 ready 或一直受阻，协调者下一步查什么？

**行动**　核对前置任务结果、决策门及 `task-list --ready`。分三组演练上游执行失败、按约完成检查却发现失败用例、存在待处理的决策门。任务就绪后由协调者选择何时派工，并指定含所需提交的工作区。

**证据**　为每组记录下游是否就绪、门的答案、派发回执和目标 `HEAD`。允许继续的业务条件从任务规格和报告判定。决策门专项用例已通过，桌面放行待实测。[验证记录](../research/VERIFICATION.md#编排相关测试) · [实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 19 章](05-orchestration.md#ch19) · [第 20 章](05-orchestration.md#ch20) · [第 22 章](05-orchestration.md#ch22)

<a id="L06"></a>

## L06　Worker 说发了问题，协调者为什么收不到？

**行动**　核对 Run、Dispatch 和消息 ID。旁观时用 `check --peek`，需要追历史时查 `inbox`。默认 `check` 会消费消息。用对应的消息 ID 执行 `reply`，另查 Agent 工具权限请求和任务决策门。

**证据**　按时间保存问题、收件箱记录、消费回执和答复。确认答复回到发问的那次派发。真实会话待实测。[编排研究](../research/02-orchestration.md#提问决策门与完成报告)

**章节**　[第 17 章](05-orchestration.md#ch17) · [第 21 章](05-orchestration.md#ch21) · [第 22 章](05-orchestration.md#ch22)

<a id="L07"></a>

## L07　Worker 消失或启动超时，直接重派会重复执行吗？

**行动**　沿 Run、Task、Dispatch 与 Request ID 查 `request-show`、`worker-show`、最近输出及工作区改动。用原请求 ID 和 `--retry-request` 取回已完成请求的结果。已取消或已熔断时停止重试。其他情况需确认最新尝试失败、旧执行者不会再写入且故障已修复，才在原 Task 上用 `--retry-of`。清理前核对[丢弃草稿的全部条件](06-governance.md#ch26)。

**证据**　保存原请求回执、进程状态、最后一次写入和重试关联。对 `lost` 或 `unverifiable` 保留原进程仍可能写入的判断。模拟终端退出用例已通过，实机退出和网络超时待验证。[验证记录](../research/VERIFICATION.md#编排相关测试) · [实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 24 章](06-governance.md#ch24) · [第 25 章](06-governance.md#ch25) · [第 26 章](06-governance.md#ch26)

<a id="L08"></a>

## L08　并发开大后，为什么验收更慢、用量更高？

**行动**　固定基准、任务图、模型、预算和验收集，只改并发上限，重复试验。分别记录运行、等待和返工时间，同时采样执行主机资源。

**证据**　每档保留验收耗时、资源峰值、模型用量和离群样本，查清最慢任务卡在派工、执行还是集成。并发规模实验待实测。[实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 19 章](05-orchestration.md#ch19) · [第 28 章](06-governance.md#ch28)

<a id="L09"></a>

## L09　两个分支各自通过，为什么合并后还是失败？

**行动**　在独立集成分支上按次纳入两个提交，每次记录 `HEAD` 并执行完整验收。Git 报文本冲突时查冲突文件和双方提交。Git 顺利合并却复现故障时，用最小失败输入查跨文件的接口或数据假设。

**证据**　保留分支测试、合并记录以及首个失败的组合与输入，再在修复后的确切提交复跑。[关键字参数冲突](../labs/parcel-lab/integration-conflict.md)用本地 Git 和 Python 复现。双 Worker 实测和文本冲突对照仍待完成。漏集成一侧的失败已复现，见 [L11](#L11)。[实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 23 章](05-orchestration.md#ch23) · [第 42 章](09-practice.md#ch42)

<a id="L10"></a>

## L10　长任务遇到重启或额度限制，接手时从哪里恢复？

**行动**　记录中断前的 Run、未完成 Task、当前 Dispatch、工作区路径和最后提交。重启后用 `run-show` 查协调者，核对恢复的会话、未消费消息与尚存进程，再决定继续、正式接管或停止。

**证据**　对照中断前后的 ID、会话与 Git 状态，标出可恢复的信息和需要重做的步骤。长时间运行待实测。[实验矩阵](../labs/README.md#实验矩阵)

**章节**　[第 11 章](03-architecture.md#ch11) · [第 17 章](05-orchestration.md#ch17) · [第 43 章](09-practice.md#ch43)

<a id="L11"></a>

## L11　Worker 都报告完成，包裹报价为什么还是算错？

**行动**　把 `labs/parcel-lab/` 复制到手册仓库之外，初始化独立 Git 仓库。在样本目录用 Python 3.12.14 复跑以下命令。

```bash
python3 -B -m unittest test_baseline
python3 -B -m unittest test_baseline check_a check_b check_order
python3 -B order.py 10000
```

起始版本分别是 4 项通过、13 项中 6 项失败，以及 `shipping=6.0 total=106.0`。从同一基准各建一份 worktree。A 在 `pricing.py` 修正免邮边界，B 在 `display.py` 用整数余数补足两位，各自跑基础集和本任务检查并提交。在独立集成分支先纳入 A，保存失败，再纳入 B，复跑完整集和报价命令。

**证据**　本地 Git/Python 实测中 A、B 各通过 7 项，仅纳入 A 时完整集失败 5 项，纳入两边后 13 项全过，命令输出 `shipping=0.00 total=100.00`。Orca 双 Worker 派工和报告流程待实测。[练习步骤](../labs/parcel-lab/README.md) · [结果与反例](../research/04-delivery.md#本机复现结果)

**章节**　[第 18 章](05-orchestration.md#ch18) · [第 23 章](05-orchestration.md#ch23) · [第 40 章](09-practice.md#ch40)

<a id="L12"></a>

## L12　候选版本通过测试，发现线上异常时如何回退和复盘？

**行动**　先登记待发布提交、上一可用版本、冒烟用例、观察窗口和回退条件。在隔离环境按第 40 章新建两个同名 Worker。若第二次启动被拒绝，或警告引用错误的派发 ID，暂停放量。恢复旧版本后，按旧版预期复测同名和异名两组。

**证据**　把评审、验收、发布和回退记录对应到实际版本。复盘保留发现与恢复的时间、用户影响、改进事项和负责人。这里是演练设计，实际发布与回退待验证。另见[包裹报价的上线判断](../research/04-delivery.md#由谁决定上线)。

**章节**　[第 40 章](09-practice.md#ch40) · [第 44 章](09-practice.md#ch44) · [第 45 章](09-practice.md#ch45)

<a id="L13"></a>

## L13　手动运行正常，为什么接入远程主机或 Bot 后失败？

**行动**　从失败的触发器开始追到实际执行主机与仓库。在相同身份、工作目录下复跑最小 CLI 请求，核对 Skills、MCP、权限和工具版本。若问题定位到 Orca 实现，用对应发行源码和最小测试复查。

**证据**　保存触发时间、执行主机、工作区、实际工具版本、退出码和结果，能对应到第一次失败的调用。自动触发和远程联调待实测。[验证记录](../research/VERIFICATION.md)

**章节**　[第 37 章](08-extensions.md#ch37) · [第 38 章](08-extensions.md#ch38) · [第 31 章](07-bots.md#ch31) · [第 39 章](08-extensions.md#ch39)

<a id="L14"></a>

## L14　日报列错了仓库，换聊天后为什么还记得旧职责？

**行动**　比对 Bot 主机、实际检出目录、分支和时间窗。新聊天共享 Bot 记忆，先查职责文件、工具与当前聊天记录。

**证据**　同一时间窗的提交短号应和 Git 一致。另验一个无提交的窗口。

**章节**　[第 29 章](07-bots.md#ch29) · [第 30 章](07-bots.md#ch30) · [第 32 章](07-bots.md#ch32)

<a id="L15"></a>

## L15　手动运行正常，定时任务为什么没发结果？

**行动**　查时区、主机唤醒时间和运行历史。区分未到期、错过宽限期、预检跳过和派发失败。手动运行绕过预检。

**证据**　将同一条规则的手动与定时记录并排对照，记录预定时间、运行 ID、状态和错误。

**章节**　[第 31 章](07-bots.md#ch31) · [第 34 章](07-bots.md#ch34)

<a id="L16"></a>

## L16　Bot 说已经处理，为什么找不到修复提交？

**行动**　区分聊天答复、自动化完成和 Worker 交付。按事项回查派发 ID 和工作区，再核对复核者实际检出的提交。

**证据**　若只看到 Bot 答复，停在“待核实”。验收需提交、分支差异、完整测试及人工决定。

**章节**　[第 33 章](07-bots.md#ch33) · [第 36 章](07-bots.md#ch36)

<a id="L17"></a>

## L17　限制了提问者，为什么外部事件仍能触发？

**行动**　分别检查直接请求名单、事件规则、连接器账号和已开会话权限。先暂停意外触发的规则，另查在途工作。

**证据**　用脱敏的事件来源、筛选条件与运行记录解释匹配原因。对外写入要另查目标端记录。

**章节**　[第 31 章](07-bots.md#ch31) · [第 32 章](07-bots.md#ch32) · [第 35 章](07-bots.md#ch35)
