# 第九篇　实践

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch40"></a>

## 第 40 章　使用 Orca 并行完成一个真实开发需求

**读者问题**　同一仓库已经有活跃的同名 Worker，再启动一个时，协调者应该看到什么？

**先修**　[第 18 章](05-orchestration.md#ch18)、[第 19 章](05-orchestration.md#ch19)、[第 23 章](05-orchestration.md#ch23)、[第 39 章](08-extensions.md#ch39)　｜　**类型**　教程

### 40.1　从公开讨论确定预期

Issue #58027 希望拒绝重复启动。对照 PR #81407，找出需要保留同名并行的情形，再为“允许启动并提醒协调者”写验收条件。

### 40.2　从修复前的提交开始课堂复演

在独立副本里分派实现和回归测试，各自约定文件和验收输入。两位 Worker 的分工属于教学设计，上游事实以 Issue、PR 和代码为据。

### 40.3　在集成提交验证启动回执

在同一本地 Runtime 和仓库下，用两个新 Task 分别创建新 worktree，显式传入相同的 `--name`。第二次启动时，确认首次派发处于 `starting`、`ready` 或 `start_unknown`。核对警告中的首次派发 ID 和新工作区。复用已有终端无法验证这条创建路径。

**图表、练习与验收**　画出两次派发的时序。在同名和异名两组输入上复演，核对两次启动均成功，只有符合条件的同名组收到重名警告。

**资料**　[Issue #58027](https://github.com/stablyai/orca/issues/58027) · [PR #81407](https://github.com/stablyai/orca/pull/81407) · [同名匹配和警告](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/same-name-worker-start.ts)

**排查与实验**　[L11 Worker 都报告完成，包裹报价为什么还是算错？](field-guide.md#L11) · [L12 候选版本通过测试，发现线上异常时如何回退和复盘？](field-guide.md#L12)

<a id="ch41"></a>

## 第 41 章　让两个 Agent 独立实现同一需求，比较结果并择一交付

**读者问题**　两份金额格式修复都通过常规用例，哪一份值得采用？

**先修**　[第 12 章](04-workspaces.md#ch12)、[第 18 章](05-orchestration.md#ch18)、[第 23 章](05-orchestration.md#ch23)　｜　**类型**　教程

### 41.1　把同一份需求交给两个工作区

从包裹实验同一基准派发相同任务，只改 `display.py`，明确输入以整数分计、输出保留两位小数。

### 41.2　让两个候选处理同一个大整数

在两个工作区先运行 `test_baseline` 和 `check_b`，再对同一个超出浮点精度边界的金额核对整数元和两位余数。

### 41.3　将选定的实现移入交付分支

只带入选中提交，重新执行格式验收，并在另一个候选的记录中注明取舍理由。

**图表、练习与验收**　并排记录两个提交对 18014398509481999 分的格式化结果。选用的实现在交付分支应给出 `180143985094819.99`，另附小额和末尾零用例。

**资料**　[实验说明](../labs/parcel-lab/README.md) · [已复核的精度反例](../research/04-delivery.md) · [工作区差异视图](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/review/diff-viewer.mdx)

**排查与实验**　[L02 拆开之后等得更久，这项工作适合几个 Agent？](field-guide.md#L02)

<a id="ch42"></a>

## 第 42 章　多个分支单独通过，合并后失败，如何定位责任改动

**读者问题**　Git 合并没有冲突，两个分支各自通过的 13 项测试为什么一起跑就报错？

**先修**　[第 13 章](04-workspaces.md#ch13)、[第 23 章](05-orchestration.md#ch23)　｜　**类型**　操作指南

### 42.1　从同一份正确报价分出两个改动

先修复运费与格式。A 在 `order.py` 用关键字传递金额，B 在 `pricing.py` 重命名形参。各自跑完整测试并记录提交。

### 42.2　定位跨文件的接口冲突

合并两份改动，保留首个 `TypeError`。从调用点的关键字查到函数定义，比对基线、A、B 和合并结果，判断哪一对改动无法共存。

### 42.3　恢复接口并补回归检查

恢复原形参名。用关键字直接调用计费函数，说明为什么原先按位置传参的单元测试没有提前发现问题。

**图表、练习与验收**　画四个版本的结果表。只有组合版本应报参数错误，修复后原 13 项全过，输入 10000 分应得到 `shipping=0.00 total=100.00`。

**资料**　[跨文件冲突复现](../labs/parcel-lab/integration-conflict.md) · [差异检查](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/review/diff-viewer.mdx)

**排查与实验**　[L09 两个分支各自通过，为什么合并后还是失败？](field-guide.md#L09)

<a id="ch43"></a>

## 第 43 章　交接一项跨会话的长期任务，恢复现场并决定是否继续

**读者问题**　新会话接手未完任务时，怎样判断上次停在哪里、是否已有 Worker 在做下一步？

**先修**　[第 11 章](03-architecture.md#ch11)、[第 17 章](05-orchestration.md#ch17)、[第 24 章](06-governance.md#ch24)、[第 26 章](06-governance.md#ch26)　｜　**类型**　操作指南

### 43.1　在暂停处留下可恢复的记录

在工作区备注中写下最后一次验证结果，交接单保留 Run、Task、Dispatch、工作区路径、提交和未提交改动。

### 43.2　让接手者独立辨认现场

从新会话对照交接单查看当前派发状态、消息和 Git 差异，找出已经落盘的修改与尚待处理的请求。

### 43.3　决定接续、等待或停止

若原 Worker 仍在执行，先查它的任务和最近消息。若已经结束，在同一提交复跑上次检查再续做。

**图表、练习与验收**　绘制交接判定表。让接手者只凭交接单找到目标工作区并重复最后一条检查，记录提交、退出码与后续决定。

**资料**　[工作区备注](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/worktree-checkpoints.mdx) · [编排 CLI](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx)

**排查与实验**　[L10 长任务遇到重启或额度限制，接手时从哪里恢复？](field-guide.md#L10)

<a id="ch44"></a>

## 第 44 章　候选版本的发布、观察与回退

**读者问题**　第 40 章的候选版本进入试用环境后，出现什么现象应暂停放量？

**先修**　[第 23 章](05-orchestration.md#ch23)、[第 28 章](06-governance.md#ch28)、[第 40 章](09-practice.md#ch40)　｜　**类型**　操作指南

### 44.1　指定候选版本和回退目标

沿用 Addy 的发布方法，在演练单上填写候选提交、上一个可用版本、试用范围、观察时段和负责人。

### 44.2　从启动者看到的结果判断是否继续

在隔离环境按[第 40 章](#ch40)的条件新建工作区，分别复跑同名和异名两组。若正常启动被拒绝或警告指错派发，暂停扩大范围。

### 44.3　恢复旧版本并验证可用性

在演练环境切回已记录的旧版本，确认版本标识，再以旧版本的预期行为复查启动路径。

**图表、练习与验收**　写一张放量与回退判定表，在隔离环境走完一次回退，保留切换前后的版本和启动回执。上游生产放量与回退经过仍待证实。

**资料**　[启动回执的实现](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/start/placement/worker-start-agent-placement.ts) · [Addy 的发布方法](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/shipping-and-launch/SKILL.md)

**排查与实验**　[L12 候选版本通过测试，发现线上异常时如何回退和复盘？](field-guide.md#L12)

<a id="ch45"></a>

## 第 45 章　把一次交付复盘写回工程

**读者问题**　怎样把这次同名派发的教训变成下一位维护者可以重复执行的检查？

**先修**　[第 24 章](06-governance.md#ch24)、[第 40 章](09-practice.md#ch40)、[第 44 章](09-practice.md#ch44)　｜　**类型**　教程

### 45.1　从记录还原一次决定

按 Matt 的 retro 方法取回原始资料，把 Issue、两次启动回执和发布演练按顺序排列，标明哪条证据改变了交付决定。

### 45.2　找出已有验收漏看了什么

逐项对照规格和现有测试，检查“同仓库同名仍能启动”和“警告指向先前派发”是否各有断言。

### 45.3　让下一位执行者复查改进

按 Poteto 的验证方法，在课堂副本中故意指错派发 ID，记录检查失败的原因，再在正确实现上复跑同一检查。

**图表、练习与验收**　用表格关联遗漏、检查入口和结果。在复盘记录中附上同一断言在故障版失败、修复版通过的记录，并指明以后在哪个环节运行该检查。

**资料**　[同名 Worker 警告](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/same-name-worker-start.ts) · [Matt 的 retro](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/retro/SKILL.md) · [Poteto 的验证实践](../research/03-skills.md)

**排查与实验**　[L12 候选版本通过测试，发现线上异常时如何回退和复盘？](field-guide.md#L12)
