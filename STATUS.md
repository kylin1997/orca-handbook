# 进度与交接

**阶段 3 三篇样章全部完成；阶段 4 已开篇，第 8、9 章按「图＋必要文字」成文，审校待做。阶段 3 收尾（样章问题记回编写规范、勾 PLAN）仍挂待办。** 当前基线为 Orca v1.4.323，2026-12-26 核对；2026-12-29 经 releases/latest 重定向确认最新稳定版为 v1.4.326，用户本轮豁免差异核对，基线暂不升级。用户要求采用最新版并在文档中标明版本。先看[报告与版本登记](research/README.md)。

## 继续工作时先读

1. [项目约定](PROJECT.md)记录用户已经确认的写书方向。书名、章节数、字数是工作假设。
2. [执行计划](PLAN.md)记录阶段和验收条件。[全书目录](book/index.md)列出九篇 45 章和 142 个小节。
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
| pstack | 0.15.51 于 2026-12-29 更新至镜像 backnotprop/pstack `d15665c4`，平铺安装于用户级 `~/.agents/skills/`，60 技能与上游 diff 一致 | 官方源 cursor/plugins 仍为 0.15.51；镜像含跨宿主模型映射的自有改写；Codex CLI 发现记录来自原宿主，本机未重跑 |
| Orca 调研 | 已取得稳定版源码、对照初查快照，完成源码地图、历史取舍、差异清单和六份报告；研究副本曾放仓库内 `references/orca/`（已忽略） | 本机 `references/` 目录已不存在，2026-12-27 的重建记录失效，需要时按[版本登记](research/README.md)重新取得；正式写作前复核最新版（现为 v1.4.326，未核对差异）；其余参考快照待重建 |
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

## 体系借鉴增补（2026-12-29）

用户确认从 ima「山贵人」《Orca 完整技术手册》系列做**主题级借鉴**：不开新章、加节或并入、来源红线不变（第三方只作选题与写法对照，结论回官方源重核）。四块已落盘提纲：

1. **认知篇**：第 3 章增 3.4「Orca 的核心概念与整体架构」（建心智模型）；[总目录](book/index.md)认知篇定位句同步。
2. **入门篇**：第 6 章插入 6.1「认识工作台：项目、工作区与会话三层」，原 6.1–6.3 顺延为 6.2–6.4；第 7 章增 7.4「把一次改动收进日常工作流」。
3. **架构篇**：第 8 章由 Electron 焦点重写为「技术架构深潜：数据流、状态机、所有权与故障域」四节，应用[结构评估](STRUCTURE-REVIEW.md) H2 四处修正（CoordinatorRuntime 为终端宿主能力抽象而非 RPC 整体、补 worker_dispatches／worker_terminal_resources 两表、三套状态机联动无 claimed、PR #9925 不作源码事实）；总目录章题与第三篇定位句同步。此即结构评估建议 A 的落盘，并纳入深潜四透镜。
4. **治理篇**：第 27 章改题「治理与安全：信任、权限、隐私、备份与审计」，增 27.4 隐私与数据最小化、27.5 备份与可恢复性、27.6 审计与治理检查点（**编者归纳**，不照搬外部「五道闸门」框架）；总目录章题同步。

**验证**　book/ 相对链接与锚点复核，本轮新增链接 0 失效。field-guide 一条指向 research/02 中文标题的锚点为检查脚本误报（标题_slug 去标点），原链接有效，该文件本轮未改。改动文件：book/01-cognition、02-getting-started、03-architecture、06-governance、index。未复跑实验，未改 research/ 与 labs/。

**遗留待确认**　H3 第 8 章③与第 19 章时序图划界（19 章改证据标注，未改）；第 9 章开头自足化＋Electron 最小背景段（D）；第 38 章先修改 9/10/12（M4）；glossary／field-guide 同步（E／F）及其余 A–J 项。规范派发时序图暂由 [research/01](research/01-architecture.md) 承载，扩写第 8、19 章前须先划界，避免两张随版本漂移的图。27.4 上报范围标「待核验」，27.6 标「编者归纳」，扩写时回官方源核对。

## 第 1、19、40 章成文（2026-12-29）

第 1 章按 unslop 与 technical-writing 标准完成中文审校：修四句（输入描述改为「以分为单位的非负整数」、起点句去退出码重复、两个 7 项拆为 4+3、并行路线长句拆分），全部链接与锚点复核有效，事实、数字与两张图未改。第 19 章从提纲扩写为文章体：去掉「样章」标记、读者问题／先修／类型行与资料／排查尾块，[总目录](book/index.md)条目同步。章首交代三段证据（请求已登记、进程已启动、Worker 已回报）的路线；时序图与规范图（[架构调研](research/01-architecture.md)承载）同一路径，按第 8 章编者注的划界只多标注认领（`local-worker-start.ts` 第 106 行）、执行位置安排（第 151 行）、就绪结算与报告提交的证据位置及 `start_unknown` 异常分支；PR #9925 按上游说明引用。19.2 给出 `dispatch-show` 示例与四标识分工，19.3 覆盖 `next`、`--retry-request`、`--retry-of` 恢复顺序与 `worker_done` 结算边界，L05、L08 融入正文。随后按同一标准完成第 19 章中文审校，修七处：「就绪判断」统一为「就绪结算」、协调者段改写消除「依据是」的指代含糊、准入句改主动语态、派发写入句去循环表述、认领段删「两个标识」空预告、事务回滚句补全过程条件、结尾侧栏信号句改为精确表述。

第 40 章从提纲扩写为文章体（教程），[总目录](book/index.md)条目同步去掉「样章」标记。40.1 以上游事实开篇（Issue #58027 希望 Reject，PR #81407 选择警告，修复已含于基线 v1.4.323），「见同名就拒绝」的取舍标注编者判断，四条验收条件先于实现落进测试并与合入行为对照；40.2 固定 PR 合入前提交为起点、在独立副本派实现与回归测试两项任务（Worker 分工明确标注课堂设计），引用第 18、23、39 章；40.3 验证时序图（图 40-1，标注课堂设计与待实测），活跃状态三值、警告原文（`Dispatch … was also started with --name …`）、新目录自动加序号与查询边界（不含其他服务器、复用终端路径）取自同版源码 `same-name-worker-start.ts` 与[编排调研](research/02-orchestration.md)，44、45 章沿用本案例，L11、L12 融入正文。本轮经 raw 取回并核对 `same-name-worker-start.ts` 源码（基线提交），SQL 净状态集为 `starting`、`ready`、`start_unknown`，与验收条件一致。随后按 PLAN 判定标准分两轮补齐教程要件：40.2 增 A、B 两张任务卡（工作区、可改文件、交付证据）与待实机验证的派工指令模板，B 的用例在实现合入前失败标注为预期产出；再增分支结构图（图 40-1：起点 → A/B 分支 → 集成分支 → 候选提交，集成分支只做纳入与验收）与「先核对报告再集成」段（报告与 Diff 逐项对照、超范围退回、按序纳入后运行全部测试并记候选提交号），开篇路线句同步补集成一步；40.3 增两次同名启动与 `dispatch-show`／`worker-show` 核对命令（占位符改为 `TASK_1`／`TASK_2`，避免与 Worker A/B 混淆），并列出「第二次成功带警告、状态一致、目录带序号」三处核对点与异名、已结束两组边界输入，验证时序图相应改号为图 40-2。新增链接与锚点复核 0 失效；未复跑实验，未改 research/ 与 labs/。随后按第 1、19 章同一标准完成第 40 章中文审校，修十一处：开篇与 40.2 起点句去重复（「收拢」改「收集」、双「起点」并句）、「规格写法落成」改「沿用规格样式」、表 B 行补「用例」主语、「只承载各自的提交」改「只放」、图 40-1 图注改「集成分支只由协调者写入」消除 A、B 指代歧义、集成段三个「核对」并为一个、「不会把本次派发自己算进去」改「不会匹配自己」、「第一次任务要选一件尚未完成的工作」改「给第一次派发安排一件短时间内不会完成的任务」、「这条路径」补明为「同名检测路径」、结尾「观察记录以……口径为准」改为「记录口径沿交付研究」。三篇样章（第 1、19、40 章）至此全部完成扩写与中文审校。

## 第 8 章成文与整体架构落盘（2026-12-29）

用户指出第三篇缺整体架构，查证发现上游存在 [docs/ARCHITECTURE.md](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/ARCHITECTURE.md)（贡献者文档，基线提交中核实），含官方进程拓扑 mermaid 图、进程职责表与 `orca terminal send` 端到端走查；此前调研登记漏收，本轮已补进 [SOURCES.md](research/SOURCES.md)（新增两条主线记录）。经用户选定，整体架构以改编图形式放在第 8 章开篇。

第 8 章按「图＋必要文字」从提纲扩写为文章体（[03-architecture.md](book/03-architecture.md#ch8)）：图 8-1 整体架构（官方改编）、图 8-2 规范派发时序（五步函数链入图）、图 8-3 四标识归属、图 8-4 三套状态机联动，8.4 用八项隔离机制表；脚手架（读者问题／先修／编者注／资料尾块）全部融入正文。落笔前经基线源码逐项核实：四表名、Request ID 主键二元组（`create-core-tables-sql.ts` L107/L116）、`worker_dispatches` 九值状态（L155–L160）、`worker_terminal_resources` 双行结构、五步函数链（`placeWorkerAgent` 在 `rpc/methods/.../start/placement/`，`updateTaskStatus` 在 `db/tasks/task-status-transition.ts` L17）、嵌套深度默认 4（`nested-worker-depth.ts` L9）、TaskStatus 六值与 DispatchStatus 五值（含 `circuit_broken`）、`consumer_generation` 围栏语义（重绑/解绑递增）。第 19 章的规范图指向由「架构调研」改为第 8 章，划界闭合。

源码核实方法已走通：GitHub API 限流时用 codeload tarball（`curl -sL https://codeload.github.com/stablyai/orca/tar.gz/d0ea8932… | tar -xz` 按目录抽取），本次基线副本暂存 `/tmp/orca-ref`（易失，重启后按上法重建）。

## 第 9 章成文（2026-12-29）

按用户确认的方案 A，第 9 章由提纲三节并为两节成文（[03-architecture.md](book/03-architecture.md#ch9)）：9.1「从一条命令到一次 RPC 调用」用图 9-1 完整路径时序图承载解析、找端点、RPC 往返三段；9.2「用响应定位失败位置」用三层失败表（参数校验／端点与传输／RPC 拒绝，各带 code、现象与排查起点）。「参数解析」单独成节内容过薄，并入路径节；开篇补最小 Electron 背景（结构评估 D 项落盘）：CLI 是独立 Node 进程，与桌面主进程不共享进程内状态，唯一接触点是元数据文件与本地连接。脚手架（读者问题／先修／资料尾块）全部融入正文，总目录章级条目不变，全书小节 143→142。

落笔前经 codeload 重建基线源码逐项核实：`runCliMain` 先 `validateCommandAndFlags` 再查 Runtime（参数错误先报出，不被连接错误掩盖，cli-main.ts L121 注释）；`orca-runtime.json` 由服务端 `writeRuntimeMetadata` 以 0600 权限发布；`findTransport` 只收 Unix 套接字与命名管道，套接字目录非私有拒发 authToken；帧为换行分隔 JSON，单帧上限 1 MiB；`parseAndAuth` 依 authToken 放行 owner 作用域，否则 `bad_request`／`unauthorized`；失败帧转 `RuntimeRpcFailureError`；`runtime_timeout` 以 `requestSent: false` 区分请求是否写出（`isRequestUnsent`）；「Orca is not running」依 pid 存活判定；重启标记期内自动重试一次；失败退出码一律 1（plugin 子命令契约除外）。本轮新增内链（L01、第 19 章、第 11 章）与锚点复核 0 失效；未复跑实验，未改 research/ 与 labs/。

## 下一次从哪里开始

1. 第 8、9 章中文审校（与样章同一标准，重点核 mermaid 语法渲染与图注用名统一）。
2. 阶段 3 收尾：把样章暴露的问题记回[编写规范](EDITORIAL.md)，并同步[执行计划](PLAN.md)阶段 3 的勾选。
3. [第 2 章](book/01-cognition.md#ch2)、[第 3 章](book/01-cognition.md#ch3)仍是提纲；[结构评估](STRUCTURE-REVIEW.md)其余建议（第 38 章先修 M4、glossary／field-guide 同步 E／F 等）待确认后执行。结构评估 D 项已随第 9 章成文落盘。

正式写作先核对最新稳定版，按[写法研究](research/05-handbook.md)分清教程和参考页。真实桌面验证缺口见[验证记录](research/VERIFICATION.md)。
