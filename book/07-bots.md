# 第七篇　Orca Bots 与自动化研发

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md) · [源码调研](../research/06-bots.md) · [实验步骤](../labs/bots.md)

从同一份[包裹报价练习](../labs/parcel-lab/README.md)出发，先检查日报，再追一次自动化，最后核对两个 Worker 的交付。文中的 CLI 片段用于辨认参数，执行前按[第 4 章](02-getting-started.md#ch4)选程序并查同版帮助。自动化运行 ID、编排 Run ID 和 Worker 派发 ID 分别记录。

<a id="ch29"></a>

## 第 29 章　认识 Orca Bots

**读者问题**　每天汇总仓库变更、临时查一个缺陷和派人修复代码，分别该用什么？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 16 章](05-orchestration.md#ch16)　｜　**类型**　原理解释

### 29.1　Bot 保存长期职责

Bot 有名称、职责、记忆和自动化，驻留在创建时选定的一台主机上。聊天、外部事件或定时任务都可以启动工作，回复可回到 Bot 聊天或设定的外部位置。

### 29.2　Agent 执行一轮工作

Agent 是实际运行的程序，例如 Claude Code 或 Codex，负责调用模型和工具。Bot 用其主机上已登录的 Agent 账号执行工作，模型用量计入该账号。

### 29.3　Worker 接任务，Coordinator 收报告

Bot 可以把代码修改交给独立 Git worktree 中的 Worker。如果采用受监管编排，Bot 的会话可以担任 Coordinator，在绑定的 Run 中派发 Task、接收 Worker 的问题和完成报告。

### 29.4　按工作频率和交付物选入口

一次性查报价边界可以直接开 Agent 会话，反复查看提交、分流新问题或汇报 CI 失败可以交给 Bot。跨仓修复若需要依赖顺序和可追查的完成报告，再由 Coordinator 组织 Worker。

**图表、练习与验收**　为每日提交摘要、临时排查报价、并行修复运费与显示画角色表，标出每项工作的入口、执行者和收报告的人。

**资料**　[Bot 的运行方式与首次任务](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#give-it-a-first-job) · [Bot 协调跨仓工作](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/use-cases.mdx#coordinate-a-feature-across-one-or-more-repos) · [受监管编排的 Run、Task 和 Dispatch](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx#core-model)

**排查与实验**　[L14 日报列错了仓库，换聊天后为什么还记得旧职责？](field-guide.md#L14)

<a id="ch30"></a>

## 第 30 章　创建并运行第一个 Bot

**读者问题**　怎样让 Bot 汇总本机 parcel-lab 的提交，并确认日报引用了正确的仓库？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 6 章](02-getting-started.md#ch6)、[第 29 章](#ch29)　｜　**类型**　教程

### 30.1　选择本机和日报模型

在侧栏选择 **Bots → + → New bot → Start from scratch**，命名为「包裹报价日报」。用 **Change** 选本机已登录的 Codex、可用模型和推理档位。

### 30.2　写清职责并创建 Bot

在创建时的职责栏写明「仅读本机 parcel-lab 的 Git 历史，在 Orca 聊天汇报，禁止修改、提交、推送和发外部消息」。先核实聊天默认权限。Orca 初始默认值为 **Full access**，练习前调到 **Ask for approval**，再点 **Create**。核对新聊天权限和仅本人访问设置。已开的会话保留原权限。

### 30.3　在 Home Chat 发出第一份日报请求

给出 [parcel-lab 练习副本](../labs/parcel-lab/README.md)的绝对路径、要读的分支和覆盖起始提交的日期区间，注明使用 UTC。让 Bot 报出仓库根目录、HEAD 和该区间内的提交短号与主题，遇到空区间就回复「无提交」。

### 30.4　用本机 Git 输出复核

在该练习副本的终端，用 `git rev-parse --show-toplevel` 和 `git rev-parse HEAD` 核对路径与提交，并用同一分支、时区和日期区间的 `git log` 核对日报。对照聊天前后的 HEAD 和 `git --no-optional-locks status --short` 输出。

**图表、练习与验收**　发送请求前记录练习副本的 HEAD 和工作区状态。第一份日报应列出起始提交，换一个无提交的日期区间验证空结果，再复核 HEAD 和工作区状态。

**资料**　[创建 Bot 和选择 Agent](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#create-a-bot) · [职责输入框实现](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/renderer/src/components/bots/create/NewBotPurposeField.tsx#L46) · [Codex 的批准模式](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/security.mdx#permissions)

**排查与实验**　[L14 日报列错了仓库，换聊天后为什么还记得旧职责？](field-guide.md#L14)

<a id="ch31"></a>

## 第 31 章　Bot 的触发机制

**读者问题**　同一份日报怎样从聊天、定时规则或外部事件启动，应该去哪里查跳过和重复的运行？

**先修**　[第 27 章](06-governance.md#ch27)、[第 30 章](#ch30)　｜　**类型**　技术参考

### 31.1　从对话或 Run now 手动启动

在 **Home Chat** 发消息会开始一轮对话，在已配置的自动化上点 **Run now** 会登记一次新运行。手动运行会跳过定时预检，适合核对提示词、目标 Bot 和结果位置。

### 31.2　按连接器设置事件过滤条件

在 **Connectors** 接入事件来源后，按事件类型和来源范围加条件，例如仅接受指定 GitHub 仓库的 CI 失败。事件规则有自己的匹配条件，由连接器支持的仓库、频道、项目或人员字段决定，**Who can ask** 管的是谁能直接向 Bot 发请求。

### 31.3　定时运行可先执行预检

定时规则保存时间与时区，由 Bot 所在的主机调度，主机休眠时无法按点执行。设置 `--precheck` 后，命令退出码为 0 才启动 Agent，非零、错误或超时会记为 `skipped_precheck`。

### 31.4　事件去重取决于运行记录

调度器在同一自动化的运行历史中按来源事件键去重，带相同主题的事件可以并入尚未结束的运行。每条合并记录保留最新事件与最多 50 个额外事件键，去重范围受自动化和已保留记录限制。

**图表、练习与验收**　画三种入口到对话或运行历史的分支图。用仅回聊天的练习规则配置 `exit 1` 预检，对照 **Run now** 产生的运行与下一次定时运行的 `skipped_precheck`。

**资料**　[连接器支持的 GitHub 事件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/connectors.mdx#github) · [定时预检](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/automations.mdx#precheck-before-a-scheduled-run) · [事件准入与去重](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-trigger-runs.ts#L185-L233) · [合并事件保留的键](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/automation-event-triggers.ts#L219-L264)

**排查与实验**　[L13 手动运行正常，为什么接入远程主机或 Bot 后失败？](field-guide.md#L13) · [L15 手动运行正常，定时任务为什么没发结果？](field-guide.md#L15) · [L17 限制了提问者，为什么外部事件仍能触发？](field-guide.md#L17)

<a id="ch32"></a>

## 第 32 章　Bot 的上下文与执行环境

**读者问题**　Bot 换了聊天或派出 Worker 后，哪些记忆、工具和权限仍然可用？

**先修**　[第 12 章](04-workspaces.md#ch12)、[第 27 章](06-governance.md#ch27)、[第 30 章](#ch30)　｜　**类型**　原理解释

### 32.1　区分 Bot 主目录与 Worker 的 worktree

Bot 的目录位于创建时选定的本机或配对主机，保存职责、记忆和技能。Bot 派发代码工作时，Worker 从自己的 Git worktree 执行，审阅其改动时按该工作区和提交定位。

### 32.2　区分共享记忆与对话历史

**Home Chat** 适合短问和配置，另开聊天可留住单项工作的对话上下文。各聊天共享 Bot 的职责文件 `SOUL.md`、记忆 `MEMORY.md` 和技能，具体问答仍归各自会话。

### 32.3　核对 Skills 和 MCP 工具来源

Bot 自有 Skills 存在主目录的 `skills/<name>/SKILL.md`，供各聊天使用。在 **Tools** 中启用 **Your MCP servers** 才会接入适用的主机服务器列表，Bot 自己添加的 MCP 工具另行管理。

### 32.4　按启动时的权限和本机账号判断可访问范围

新聊天继承 Orca 的聊天权限，Bot 可以为新聊天设覆盖值，已有聊天保留原权限。Bot 使用该主机上的账号和工具，配置 **Ask for approval** 时由所选 Agent 决定何时请求批准，职责文件则给模型提供工作指令。

**图表、练习与验收**　画 Bot 主目录、两个聊天和 Worker 工作区的关系图。在两次聊天中核对同一份日报职责与工具清单，再用各自会话历史定位首次请求。

**资料**　[Home Chat 与独立聊天](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#home-chat-or-a-separate-chat) · [Bot 主目录与 Markdown 文件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/bots/bot-home.ts#L1-L16) · [Bot 自有技能目录](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/bots/bot-own-skills.ts#L63-L103) · [Bot 的主机 MCP 配置](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/agents/mcp-servers.mdx#in-a-repository-and-for-bots) · [聊天权限](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/security.mdx#permissions)

**排查与实验**　[L14 日报列错了仓库，换聊天后为什么还记得旧职责？](field-guide.md#L14) · [L17 限制了提问者，为什么外部事件仍能触发？](field-guide.md#L17)

<a id="ch33"></a>

## 第 33 章　Bot 与多 Agent 协作

**读者问题**　CI 报告报价测试失败，谁负责派人修复、收取复核意见和决定是否合并？

**先修**　[第 19 章](05-orchestration.md#ch19)、[第 31 章](#ch31)、[第 32 章](#ch32)　｜　**类型**　操作指南

### 33.1　从 Bot 的事项派出编码 Worker

在 Bot 自己的聊天中用 `orca orchestration worker-start` 派发修复任务，用 `--item <n>` 关联事项。为独立的 Git 改动指定 `--worktree new-child --name <name> --repo <git-repo>`，记下回执里的 Dispatch ID。

### 33.2　把后续工作交给另一位协调者

若另一位协调者已负责这个版本，用 `orchestration send --to run:<id>` 发去失败用例、目标提交和待决问题，由接手者在自己的 Run 中拆 Task。若接手者是本机的另一个 Bot，用 `--to bot:<name> --type handoff` 唤醒它，本机 Bot 间的 `status` 只在事项中留记录。

### 33.3　让独立的 Worker 复核同一提交

由负责该事项的 Bot 另派审阅 Worker，在规格里写明修复提交和报价边界用例，并用同一事项编号关联审阅。收齐两份回报后，比对实现者交付的提交与审阅者实际测试的提交。

### 33.4　把合并决定交还给负责人

复核结束后，把 PR、测试结果和剩余风险写入事项，用 `orca bot item set` 的 `--status needs-you`、`--ask` 和 `--option` 提请负责人选择合并或退回。这个案例约定由负责人决定合并，代码审阅意见和负责人的答复分别留档。

**图表、练习与验收**　给一条失败的报价测试画协作时序图。在图中标出事项编号、两个 Dispatch ID、被测提交，以及谁回答了合并问题。

**资料**　[Bot 工作区和事项](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#L50-L65) · [Worker 与事项的关联](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-worker-specs.ts#L45) · [消息接收方与交接类型](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-send-spec.ts#L18-L32) · [事项的人工决策入口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/bot-items.ts#L76)

**排查与实验**　[L16 Bot 说已经处理，为什么找不到修复提交？](field-guide.md#L16)

<a id="ch34"></a>

## 第 34 章　Bot 的运行机制与源码解析

**读者问题**　昨天的定时检查没发结果，怎样查出它当时是否到期、是否开始派发，以及重启后能否补跑？

**先修**　[第 30 章](#ch30)、[第 31 章](#ch31)　｜　**类型**　原理解释

### 34.1　用定义 ID 找到一次运行的记录

从 `Automation` 读出 Bot 目标、时区和 `nextRunAt`，再按 `automationId` 查持久化的 `automationRuns`。同一定义可以有多条历史记录，每条都有自己的 ID、触发方式和预定时间。

### 34.2　跟踪调度器怎样选中到期任务

沿 `AutomationService` 的调度周期进入 `runDueAutomations`。周期任务按 `nextRunAt` 加错峰延迟判断是否到期，一次性等待按自己的截止时间判断。

### 34.3　分清排队、派发与回合结束

按自动化运行 ID 对照 `pending`、`dispatching`、`dispatched` 和 `completed`，分别定位等待认领、正在派发、已交给 Agent 和回合结束。若记录停在 `skipped_precheck` 或 `dispatch_failed`，再查预检结果或错误原因。

### 34.4　判断睡眠和重启后哪次运行能补上

主机从睡眠恢复后，调度器等系统持续清醒再检查到期项。进程重启时，周期任务可保留最近一次尚未认领的 `pending` 记录，再按宽限期和更新的到期时刻决定是否补跑，已在派发的记录可能已到达 Agent，不能按同一规则重发。

**图表、练习与验收**　给同一周期任务画三条时间线，分别把重启放在认领前、派发中和宽限期外。对每条标出原自动化运行 ID、恢复代码检查的字段和可能的下一步。

**资料**　[自动化定义](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/automations/automation-definition.ts#L46-L100) · [历史记录的持久化](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/persistence/scheduling-automations/automation-run-operations.ts#L109-L175) · [到期判断](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-due-runs.ts#L14-L89) · [运行状态](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/automations/history/automation-run.ts#L7-L23) · [唤醒后的调度条件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/dispatch/automation-wake-settle.ts) · [重启补跑判定](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/dispatch/automation-restart-catch-up.ts#L9-L78)

**排查与实验**　[L15 手动运行正常，定时任务为什么没发结果？](field-guide.md#L15)

<a id="ch35"></a>

## 第 35 章　无人值守任务的工程治理

**读者问题**　每小时检查报价服务时，怎样约束权限和开销，并查清重复执行的原因？

**先修**　[第 32 章](#ch32)、[第 34 章](#ch34)　｜　**类型**　操作指南

### 35.1　分别核对调用者、事件来源和执行权限

为 Bot 的新会话选择 Agent 支持的权限模式，检查已开会话仍沿用的设置。逐项核对谁能直接提问、事件规则监听哪些人和地点，以及连接器使用谁的账号，以免把直接提问名单误用作事件过滤条件。

### 35.2　查清哪一轮已排队，再决定是否重试

同一定义已有一轮正在派发、另一轮定时运行在排队时，再到期会记录 `earlierRunQueued`，后续同类跳过可合并。对启动失败的记录核对外部操作是否已生效，再用 **Rerun** 保留原定时间和事件，**Run now** 以当前时间另开一轮。

### 35.3　给预检和实际工作分别设时限

`--precheck-timeout` 默认给定时预检 60 秒，预检超时记为 `skipped_precheck`，手动运行会绕过预检。若要求报价测试在十分钟内停止，在测试程序或 CI 作业上实施该时限，因为 `automations cancel-run` 结束运行记录后，Agent 仍可继续工作。

### 35.4　按运行核对用量，在计费端落实预算

用 `orca automations runs --id <automationId> --json` 取得运行历史，按自动化运行 ID 对照状态、触发方式、Token 和 `estimatedCostUsd`，用量为 `unavailable` 时保留原因。若团队要求超支即停，记录实际计费账号和能强制执行的配额，审计时把估算值与供应商账单核对。

**图表、练习与验收**　给一次按时完成、一次预检超时和一次手动重试填运行台账。每行都应能追到触发方式、是否执行了测试和可获得的费用证据，另注明总时限与配额分别由哪里执行。

**资料**　[官方权限与事件访问说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/security.mdx#L34-L78) · [定时运行的排队条件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-trigger-runs.ts#L95-L139) · [指定运行的重试](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-rerun.ts#L15-L47) · [预检与取消的范围](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orca-cli/references/automations.md#L14-L24) · [用量与费用字段](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/automations/history/automation-run.ts#L83-L117)

**排查与实验**　[L17 限制了提问者，为什么外部事件仍能触发？](field-guide.md#L17)

<a id="ch36"></a>

## 第 36 章　Bot 实战案例

**读者问题**　同一个日报 Bot 要扩展到 PR 评审、缺陷修复和夜间巡检，哪些能力需要另外接入？

**先修**　[第 30 章](#ch30)、[第 33 章](#ch33)、[第 35 章](#ch35)　｜　**类型**　教程

### 36.1　从一份可以逐行核实的日报开始

先让 Bot 在聊天中报告一段固定时间内的改动。取一条真实提交反查摘要，另用没有提交的时间段验证它会明确报告空结果。详见[隔离实验](../labs/bots.md)。

### 36.2　给十种任务分别选入口和交付证据

前七项改编自官方示例，后三项是课程设计。表中的输入需要事先配置。Bot 能发起工作，不代表它已获得仓库写入、部署或外发权限。

| 场景 | 入口与依赖 | 验收动作 |
| --- | --- | --- |
| 研发日报 | 工作日定时，指定本地仓库 | 用相同时间窗口的 Git 历史核对摘要 |
| Code Review | GitHub 评审请求，或在聊天里给出本地 Diff | 对照目标提交、文件和行号复查一条意见 |
| Issue 分析 | Linear 新问题，或手动提供脱敏描述 | 在干净副本复现，区分观察和推测 |
| 自动修复 | 聊天或 Slack 报障，Worker 在新工作区改动 | 保留修复前失败和修复后通过的同一用例，提交给人评审 |
| CI 故障分析 | GitHub 检查失败事件，另需读取失败日志的权限 | 指出首先失败的步骤和最小复跑命令 |
| 文档维护 | 提供代码差异与文档目录 | 用当前版本重跑受影响的命令，返回文档补丁 |
| 发布检查 | 在聊天中给出两个版本和发布记录 | 对照版本差异检查发布说明，列出缺少的验证项 |
| 技术债巡检 | 定时调用项目已有的静态检查工具 | 与同规则的上次报告比较，只列新增问题 |
| 依赖升级 | 提供依赖清单、包管理器与隔离测试环境 | 检查锁文件差异并跑回归测试，保留失败版本 |
| 夜间研发 | 定时任务、限定范围的 Worker 和外部作业时限 | 次日核对未决审批、提交和费用。缺少配额控制时只生成计划 |

### 36.3　把日报中的异常交给 Worker

保留原日报 Bot 的只读职责。把包裹练习的错误报价交给另一个获准派发修复的 Bot，让它 建立事项，派发运费修复，再交给另一位 Worker 在指定提交上复测。把“运费规则已修好”和“完整报价可交付”分成两个判断。

### 36.4　第二天检查是否值得继续自动运行

若自动化重复发起修复、找不到被测提交或缺少审批依据，先暂停规则，单独核实在途任务。修正触发条件后，用同一输入复验。

**图表、练习与验收**　选一项只读任务和一项会改代码的任务，填入触发来源、执行账号、可写范围、人工决定和验证证据。另一位读者应能据此判断哪项工作还没有完成。

**资料**　[官方场景](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/use-cases.mdx) · [连接器](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/connectors.mdx) · [权限边界](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/security.mdx)

**排查与实验**　[L16 Bot 说已经处理，为什么找不到修复提交？](field-guide.md#L16)
