# 进度与交接

**阶段 2 三级目录已完成。下一步是阶段 3，试写第 1、19、40 章。** 当前基线为 Orca v1.4.323，2026-12-26 核对。用户要求采用最新版并在文档中标明版本。先看[报告与版本登记](research/README.md)。

## 继续工作时先读

1. [项目约定](PROJECT.md)记录用户已经确认的写书方向。书名、章节数、字数是工作假设。
2. [执行计划](PLAN.md)记录阶段和验收条件。[全书目录](book/index.md)列出九篇 45 章和 143 个小节。
3. [编写规范](EDITORIAL.md)记录需要使用的技能。[证据索引](research/SOURCES.md)列出固定版本的资料和待查调用链。

本地仓库为 `/Users/kylin/Workspace/orca-handbook`，主分支 `main`，远端 `origin` 为 https://github.com/kylin1997/orca-handbook.git 。路径随项目移动时以 Git 根目录为准。

## 端到端交付课程的范围

用户希望用 Orca 串起同一个项目的需求澄清、计划、并行编码、测试、评审、上线和复盘。课程资料清单经用户调整，保留以下三项，具体技能与组合见[Skills 研究](research/03-skills.md)。

- [mattpocock/skills](https://github.com/mattpocock/skills) 用于逐个追问需求，走完设计决策树。
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 用于研究计划、测试、评审和发布流程。
- [Poteto 的工程实践](https://pstack.ganhai.cloud/from-poteto/) 用于研究如何组织 Agent 协作和验证结果。

Cursor 官方 pstack 仍用于本书的调研、写作与审校。[交付路线](book/index.md#delivery)从第 18 章的需求规格贯穿到第 44 章的发布与回退、第 45 章的复盘。

## 已完成与未完成

| 事项 | 当前依据 | 待办 |
| --- | --- | --- |
| 项目立项 | 已确认研究对象、阿里云手册参照、九篇结构、四个配套板块、六个编写阶段与交付格式 | 以三篇样章检验篇幅和阅读路径 |
| pstack | Cursor 官方 0.15.51 安装于 `~/.agents/skills/pstack/`，60 技能齐全，2026-12-27 本机核验 | Codex CLI 发现记录来自原宿主，本机未重跑 |
| Orca 调研 | 已取得稳定版源码、对照初查快照，完成源码地图、历史取舍、差异清单和六份报告；研究副本在仓库内 `references/orca/`（已忽略） | 正式写作前复核最新版；其余参考快照待重建 |
| 实验 | 4 个上游测试文件共 26 项通过。Git 双分支练习完整集通过 13 项，另复现两个漏测反例 | 真实桌面、模型账号、远程执行、成本与上线尚未实测 |
| 书稿 | 已完成三级提纲、[问题与实验索引](book/field-guide.md)、[术语表](book/glossary.md) | 当前仅为提纲，样章与完整教程待写 |

## 阶段 2 验收（增补前）

已核对 38 个章锚点、114 个小节编号、先修顺序、13 项问题与章节的双向链接、20 条术语及固定提交的资料路径。独立复核后补充了取消任务后的清理条件、同名 Worker 警告的复现前提，以及[两个改动合并后才触发的接口冲突](labs/parcel-lab/integration-conflict.md)。本地 Git/Python 实验与真实 Orca 运行分别记录。

## 主编复核（2026-12-26）

再次核对 GitHub 最新稳定版为 v1.4.323。修正第 4 至 7 章的 CLI 注册、权限预检与工作区创建顺序，移除架构调研页中 `worker-show` 不接受的 `--full`。第 25、26 章和问题库补充分辨熔断、取消和放弃派发的条件，L12 沿用第 40 章的案例。复核依据是固定版本的命令规格、技能说明及本地 Git/Python 实验，Orca 桌面与远程场景仍待实测。

## Bots 增补（2026-12-26）

[第七篇](book/07-bots.md)将原第 31 章扩为第 29 至 36 章，含 32 节与 10 个场景。原扩展篇其他章节移至第 37 至 39 章，实践篇移至第 40 至 45 章。现有九篇 45 章、143 节、17 个问题、24 项术语。已复核编号、链接和双向索引。

[专项调研](research/06-bots.md)与[实验设计](labs/bots.md)分别记录源码依据和待复现路径。Bot 相关上游测试 8 项通过，另有 1 项超时、1 项因依赖未执行，详见[验证记录](research/VERIFICATION.md)。桌面触发与真实 Worker 交接待实测。

## 环境重建（2026-12-27）

换机到本机后重建了调研基础。Orca v1.4.323 源码归档经 codeload 通道下载并解包到仓库内 `references/orca/`（已加入 `.gitignore`），标签 `v1.4.323` 解引用提交 `d0ea8932dcc60124d16507afa9c7b3b31a541d27`，与版本登记一致；GitHub API 复核当日最新稳定发布仍为 v1.4.323。pstack 0.15.51 在 `~/.agents/skills/pstack/` 核验通过，60 技能与 LICENSE 齐全。本地仓库已与 `origin/main` 同步。addyosmani、mattpocock、阿里云手册与 Poteto 快照尚未在本机重建，见[版本登记](research/README.md)。

## 样章取证口径调整（2026-12-27）

用户确认不需要用 Orca 实跑示例取证，也不复跑实验，共识性结论直接陈述。第 1 章 1.1–1.3 已扩写为正文，本轮删除耗时与成本的待实测结果表、「拿到数据前不下结论」的实测前置要求，以及双 Worker 派工待实测的附注。修复耗时比较改为直接计算：串行是两项之和，并行取较长一项。实验依据只沿用 labs/ 与 research/ 的既有本地 Git/Python 记录，并保留来源标注。章内事实已对照[交付研究](research/04-delivery.md)、[包裹报价练习](labs/parcel-lab/README.md)与[关键字参数冲突](labs/parcel-lab/integration-conflict.md)核对，未复跑任何实验。

## 第 1 章改为文章体（2026-12-27）

按用户要求去掉文件抬头的「适用版本」行和第 1 章的研究式脚手架（读者问题／先修／类型行、资料／排查与实验尾块），章题不再带「样章」标记，[总目录](book/index.md)条目同步。文体参照阿里云手册第 11 章固定提交 `d7ba32ea` 原文，经 GitHub API contents 接口取得（blob sha `2e963cd7087a5cfb36715210cb8ee53f7d37592d`）：开篇补本章路线句，尾块链接全部融入正文句子，L02/L09/L11 与实验记录保持可达。事实、数字、相对链接和两张 Mermaid 图未改动，未复跑实验。新约定记入[编写规范](EDITORIAL.md#书稿正文的文体)，研究类文档的版本标注不变；第 2、3 章仍是提纲，扩写时沿用。

## 篇文件名与篇名对齐（2026-12-27）

按用户要求核对 `book/` 下 9 个篇文件，文件名改为与篇标题一致：`01-cognition.md`（认知）、`02-getting-started.md`（入门）、`03-architecture.md`（架构）、`09-practice.md`（实践）；工作空间、编排、工程治理、Bots、扩展 5 个文件名原本一致，未改。仓库内全部链接已同步替换，未发现旧文件名残留。顺带修复上一轮改写第 1 章时丢失的 `ch1` 锚点和被转义成 `\<a id="ch2">`、`\<a id="ch3">` 的两个锚点。31 个 Markdown 文件的相对链接与锚点复核 0 处失效。

## 结构评估（2026-12-27）

完成全书结构评估，报告见 [STRUCTURE-REVIEW.md](STRUCTURE-REVIEW.md)。结论：九篇 45 章构成整体，交付主线与调度核心连贯，488 条相对链接 0 失效，无需合并或重新编号的篇。第 8 章重设计（调度与管理多个 Coding Agent）方向成立，八项隔离协同机制均在源码定位；落盘前须修正四处：合同文件职责表述、补 worker_dispatches/worker_terminal_resources 两表、状态机为三套联动（无 claimed 状态）、PR #9925 归上游说明。第 8 章③与第 19 章时序图需划界：8 章拥有规范图与状态机，19 章改证据标注。报告附高/中/低问题清单与 A–J 落盘建议，均待用户确认后执行；本轮未改 book/，未复跑实验。

## 下一次从哪里开始

1. [第 1 章](book/01-cognition.md#ch1) 1.1–1.3 已成文章体，下一步做中文审校；第 2、3 章仍是提纲，扩写时按[编写规范](EDITORIAL.md#书稿正文的文体)去掉脚手架。
2. [第 19 章](book/05-orchestration.md#ch19)沿[编排调研](research/02-orchestration.md)画出启动时序图。分别找出请求已登记、进程已启动与 Worker 已回报的证据。
3. [第 40 章](book/09-practice.md#ch40)选取 [Issue #58027](https://github.com/stablyai/orca/issues/58027) 与 [PR #81407](https://github.com/stablyai/orca/pull/81407)。需求最初希望拒绝重复启动，合入方案为提醒，保留合法的同名并行。先取合入前的工程起点，再设计独立重演，区分上游事实、课堂方案及本地运行记录。第 44、45 章沿用该案例。尚未发布或回退任何真实服务。
4. [结构评估](STRUCTURE-REVIEW.md)的 A–J 落盘建议（含第 8 章重写与第 19 章划界）待用户确认后另行执行。

正式写作先核对最新稳定版，按[写法研究](research/05-handbook.md)分清教程和参考页。真实桌面验证缺口见[验证记录](research/VERIFICATION.md)。
