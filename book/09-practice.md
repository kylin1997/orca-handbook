# 第九篇　实践

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch40"></a>

## 第 40 章　使用 Orca 并行完成一个真实开发需求

一个 Worker 还在启动中，协调者又用相同的名称启动了第二个，仓库里出现了两个同名的工作区。[Issue #58027](https://github.com/stablyai/orca/issues/58027) 报告了这件事，作者希望直接拒绝重复启动；合入的 [PR #81407](https://github.com/stablyai/orca/pull/81407) 选择了另一条路：允许启动，同时向协调者发一条重名警告。本章用这条公开线索重演一个真实需求的完整过程：先从讨论确定预期，再在独立副本里把修复拆成实现与回归测试两项并行任务，收集两份报告并集成，最后在集成提交上验证同名启动的回执。两位 Worker 的分工是课堂设计，公开记录只能证明上游的讨论和改动；真实 Orca 桌面与双 Worker 派工尚未实测，验证步骤按这一口径标注。

### 40.1　从公开讨论确定预期

先看上游发生了什么。Issue #58027 的作者观察到，启动过程中再次使用相同名称会出现第二个工作区，于是希望拒绝重复启动。PR #81407 没有采纳拒绝，而是让第二次启动照常进行，并在回执里指出先前的同名派发。该修复已包含在手册基线 v1.4.323 中，实现见[同名匹配和警告](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/same-name-worker-start.ts)。

不能见同名就拒绝。同名的两次派发不一定是同一件工作：协调者可能刻意并行两个同名尝试，也可能在重放一次尚未完成的请求。名称是给人看的标签，不是请求的身份；重放由 Request ID 的重试语义承担，见[第 19 章](05-orchestration.md#ch19)。把「见同名就拒绝」写成规则，会拦下合法的并行；把「同名要提醒」写成规则，两个目标都保得住。这是从 PR 的取舍反推的编者判断，理由落在验收条件里。

按[第 18 章](05-orchestration.md#ch18)的方法先问一个问题：同名是否一定表示重复工作？回答「否」之后，把「允许启动并提醒协调者」写成四条验收条件，先于实现落进测试。

1. 第一次派发处于 `starting`、`ready` 或 `start_unknown` 时，同名启动不被拒绝，并新建工作区。
2. 回执携带重名警告，警告含第一次派发的 Dispatch ID、其状态、相同名称和新工作区。
3. 第一次派发已结束后，同名启动不再发警告。
4. 异名启动从不发这条警告。

前两条对应 Issue 要求的可见提醒，后两条划出警告的边界。合入实现的实际行为与这四条一致：查询只读取未完成的派发，注释写明只看 live worker，认定的活跃状态恰好是 `starting`、`ready`、`start_unknown` 三个。

### 40.2　从修复前的提交开始课堂复演

复演从 PR #81407 合入之前的提交开始：把该提交固定为起点，复制成独立副本，不在公开仓库上做实验；本地构建与测试入口沿[第 39 章](08-extensions.md#ch39)的流程。

在独立副本里派两项并行任务。Worker A 实现同名检测与警告，可改文件限定在派发数据库的查询与格式化模块；Worker B 写回归测试，可改文件限定在测试目录，用例与 40.1 的四条验收条件一一对应。A、B 从同一基准提交各建一个 worktree，分别回报 Task ID、Dispatch ID、提交与测试输出，收集报告与集成的做法见[第 23 章](05-orchestration.md#ch23)。

两张任务卡沿用[交付研究](../research/04-delivery.md#先定义用户收到的结果)的规格样式。

| 任务 | 工作区与可改文件 | 交付证据 |
| --- | --- | --- |
| A 实现 | 从合入前起点新建，限派发数据库的查询与格式化模块 | 同名且活跃一组发出警告，其余三组不发；提交号与测试输出 |
| B 回归测试 | 同一起点另建，限测试目录 | 四组用例对齐 40.1 的验收条件，实现合入前用例失败是预期产出；提交号与测试输出 |

协调者的派工指令按[交付研究](../research/04-delivery.md)的口径写成待实机验证的模板。

```text
在独立副本的 Orca 仓库重演同名启动修复。
固定起点为 PR #81407 合入前的提交，先记录基准提交号。
按 A、B 两张任务卡创建任务：A 限派发数据库模块，B 限测试目录。
A、B 各自从基准提交建一个 worktree，只在自己的分支本地提交。
分别回报 Task ID、Dispatch ID、工作区、提交与测试输出。
两份报告到齐后核对实际改动，在新的集成分支纳入两份提交并运行全部测试。
```

分支按下面的结构组织。A、B 分支只放各自的提交，集成分支只做纳入与验收，不夹带新改动。

```mermaid
flowchart TD
    S["PR #81407 合入前起点（独立副本）"] --> A["A 分支：同名检测与警告"]
    S --> B["B 分支：四组回归用例"]
    A --> I["集成分支：纳入两份提交，运行全部测试"]
    B --> I
    I --> C["候选提交"]
```

图 40-1　复演的分支结构。集成分支只由协调者写入。

两份报告到齐后先核对再集成。沿[第 23 章](05-orchestration.md#ch23)的做法，把每份报告的提交号、测试输出与实际 Diff 一一对上，超出任务卡范围的改动退回修改；随后在集成分支按序纳入两份提交，运行 Orca 全部测试并带上 B 的四组用例。全部通过后记下候选提交号，40.3 的行为验证就在这个提交上做。

两项任务的边界属于教学设计，公开记录只能证明 Issue、PR 和最终代码；上游实际如何分工开发，不以本节为准。

### 40.3　在集成提交验证启动回执

把 A、B 的提交合入集成分支后，在同一本地 Runtime 和同一仓库下做行为验证。用两个新 Task 分别创建新 worktree，显式传入相同的 `--name`。

```mermaid
sequenceDiagram
    participant C as 协调者
    participant R as Runtime
    participant D as worker_dispatches 表
    C->>R: 第一次 worker-start，--name 相同名称
    R->>D: 创建派发 D1，状态 starting
    C->>R: 第二次 worker-start，同名
    R->>D: 创建派发 D2
    R->>D: 查询更早的同名活跃派发
    D-->>R: 命中 D1，状态 starting
    R-->>C: 回执成功，附重名警告
    Note over R,C: 警告含 D1 的 ID、状态、名称与新工作区
```

图 40-2　同名两次派发的验证时序。此图为课堂设计，真实双 Worker 派工待实测。

第二次启动应当成功。查询认定的活跃状态是 `starting`、`ready` 和 `start_unknown`，并且只比较更早的派发，不会匹配自己。回执中的警告引用第一次派发的 Dispatch ID 与当时状态，并给出新工作区；同版源码的警告原文以 `Dispatch … was also started with --name …` 开头，结尾提醒「If both do the same work, stop one」。新工作区的目录按同名规则自动加序号，这条上游行为记录在[编排调研](../research/02-orchestration.md#三次修复揭示的故障)。

验证用的命令按[架构调研](../research/01-architecture.md)的占位符约定给出。`worker-start` 的完整参数以同版[Worker 命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-worker-specs.ts#L57)为准，这里只示意两次同名启动的结构。

```bash
# 第一次派发：新任务、新工作区，显式命名
orca orchestration worker-start --task "$TASK_1" --name "$WORKER_NAME"
# 第二次派发：另一个新任务，同名
orca orchestration worker-start --task "$TASK_2" --name "$WORKER_NAME"
# 核对警告引用的第一次派发与第二次派发的新工作区
orca orchestration dispatch-show --task "$TASK_1" --json
orca orchestration worker-show --dispatch "$DISPATCH_2" --json
```

占位符从真实回执取值，命令名按[第 4 章](02-getting-started.md#ch4)的终端规则替换。给第一次派发安排一件短时间内不会完成的任务，保证第二次启动落在它仍活跃的窗口内。核对三处：第二次回执照常成功并带警告，`dispatch-show` 查到的第一次派发状态与警告里的状态一致，新工作区目录带序号。

在同一仓库再补两组边界输入：换一个名称启动，回执不应带这条警告；等第一次派发结束后再用同名启动，也不应触发。复用已有终端无法验证同名检测路径，因为警告只覆盖新建工作区的启动，源码还注明建在其他服务器的派发不在查询之列。

本章的案例到此停在候选版本。允许启动并提醒协调者的取舍、四条验收条件和回归用例，原样带进[第 44 章](09-practice.md#ch44)的发布与回退演练，以及[第 45 章](09-practice.md#ch45)的复盘。候选版本通过测试、线上发现异常时的完整回退路线见 [L12](field-guide.md#L12)；报告完成不等于交付正确的教训见 [L11](field-guide.md#L11)。发布与回退尚未在真实环境执行，记录口径沿[交付研究](../research/04-delivery.md#由谁决定上线)。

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
