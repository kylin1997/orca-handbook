# Orca Handbook 结构评估（2026-12-27）

**评估范围**　book/ 九篇 45 章三级提纲、field-guide 17 问、glossary 24 术语，对照 PROJECT/PLAN/STATUS/EDITORIAL 与 research/ 六份调研。第 1 章已成文章体，其余章节为提纲。第 8 章重设计是待落盘提案，本评估一并核验其源码依据与连锁影响。只读评估：未改章节正文，未复跑任何实验。

**方法**　(1) 通读全部篇文件、索引、问题库与术语表；(2) 脚本核对 31 个 Markdown 文件的相对链接与锚点；(3) 在 `references/orca/`（v1.4.323，提交 `d0ea8932dcc6`）只读核验第 8 章提案的每项机制声称；(4) 对照 PROJECT.md 读者学习结果表查缺口。下文区分事实（带定位）与编者判断。

## 一、整体连贯性结论

**系列构成一个整体。** 交付主线（需求→计划→并行编码→测试→评审→上线→复盘）与「多 Agent 调度管理」核心两条线索从头到尾有章节承接；九篇递进成立；488 条相对链接 0 失效；17 问、24 术语与章节的双向映射基本完整。没有需要合并或重新编号的篇。

主要结构风险集中在第 8 章：现行 Electron 焦点脱离全书核心与读者承诺，**重设计方向正确、源码层面站得住**；但提案有四处事实放大必须先修正，且第 8 章③与第 19 章的时序图必须事先分工，否则会制造新的重复。次要问题：第 2 章与第 1 章重复、代码评审方法无主讲章、术语表缺项、少量映射与措辞微调。

## 二、七维评估

### 维度 1　主线贯穿 —— 成立，一处断点待修

事实：
- 交付路线五步与章节一一对应（index.md#delivery）：澄清需求→18 章；拆分与派工→19/20 章；测试与评审→23/40 章；发布与回退→44 章；复盘→45 章。
- 包裹报价练习贯穿全书：1 章（判断）→6 章（单 Agent 首修）→16/18 章（协作方式与 A/B/C 规格）→20/23 章（依赖与集成验收）→28 章（量化）→41/42 章（择一交付与冲突定位变体）→30/33/36 章（Bot 自动化同一练习）。
- 调度核心线索连续：3 章（角色）→16/17 章（协作方式与 Run 绑定）→19 章（一次派发）→20 章（谁决定下一次派工）→21/22 章（消息与决策门）→23 章（结算与集成）→24–26 章（取证/恢复/清理）→33/34 章（Bot 担任协调者与自动化引擎）。

断点：现行第 8 章（03-architecture.md:7–29）讲 BrowserWindow/preload/IPC，与交付主线无承接，PROJECT.md 读者学习结果表也没有 Electron 内部机制的要求。重设计消除该断点。另一处缺口是评审方法无主讲章（问题 M2）。

### 维度 2　篇的递进 —— 成立，无需合并

事实：先修图是多入口 DAG，不是单链（服务三入口设计）：12←6；16←3/6/12；17←10/16；19←9/17/18；24←19/21/23；29←5/16；40←18/19/23/39。各篇内部递进完整，Bots 篇 8 章按「概念→首跑→触发→环境→协作→机制→治理→案例」组织。

编者判断：认知→入门→架构→工作空间→编排→治理→Bots→扩展→实践的顺序可辩护（先判断、再单 Agent 成功、再机制、再隔离、再受监管并行、再故障治理、再无人值守、再接入部署、最后综合案例）。两处小错位：(a) 配对服务器概念在 10.2、25.1、32.1 先于第 38 章的定义出现（M4）；(b) 认知篇最薄，第 2 章提纲几乎是第 1 章 §1.3 的复述（M1）。没有可合并的篇；重新编号会波及 45 章 143 节与全部交叉链接，成本远大于收益。

### 维度 3　章的角色与重复 —— 总体各有职责，三处需划界

- **第 8 章③ vs 第 19 章（最大重复风险，H3）**：19 章练习要求「补全协调者、CLI、Runtime、数据库、Worker 的时序图」（05-orchestration.md:105），research/01-architecture.md:11–27 已有同一张图。新 8 章③再画一张派发时序图，会出现两张随版本漂移的图。划界建议：第 8 章拥有规范时序图与三套状态机（回答「机器保证什么」），第 19 章改为在该图上标注可复查证据与异常分支（starting/start_unknown/回执 next，回答「每一步怎么验证」），不再重画。19 章尚未扩写，现在调整成本最低。
- **第 8 章① vs 第 3 章**：角色轴不同——3 章是开发者/编码 Agent/Orca/Git 的外部责任，8 章是协调者/Runtime/Worker 的内部组件，互补不重复，需互链。注意「协调者」是担任角色的 Agent 会话（17 章），不是独立进程。
- **第 8 章② vs 第 24 章**：8 章定义标识与存储设计，24 章用标识取证（run-show/dispatch-show/worker-show），不重复。术语表 Dispatch/Request ID 主讲现指 24/25（操作主讲），重设计后概念主讲宜改 8 章（M3）。
- **第 8 章④ vs 12/21/22/25/26/11 章**：worktree 细节归 12，收件箱与门归 21/22，重试与熔断归 25，abandon 与清理归 26，进程与界面恢复归 11。8 章④只做一段式机制地图加链接。consumer_generation、嵌套 depth 目前在 book/ 与 research/ 均无覆盖（grep 0 命中），是 8 章④真正的新增内容，不是重复。
- **第 1–3 章 vs 后文**：1 章 §1.2 集成验收预告与 23 章、§1.1 worktree 预告与 12 章是合理螺旋。42 章与 1 章 §1.2 共用关键字冲突案例，但 42 章增量在定位责任改动与补回归检查（09-practice.md:65–77），写作时保持该增量。第 2 章需重新定位为可复用判断清单（M1）。
- **恢复分层清晰**：11 章（进程/界面现场）≠25 章（在途派发恢复）≠34.4（自动化补跑）≠43 章（跨会话任务交接），建议加互链防误读（L4）。

### 维度 4　第 8 章重设计的连锁影响 —— 方向成立，波及面可控

事实：全仓引用第 8 章的位置共 5 处——index.md:32（章题）、03-architecture.md:7（章题）、03-architecture.md:37（9 章先修）、08-extensions.md:37（38 章先修）、field-guide.md:17（L01 章节列）。`#ch8` 是显式锚点，改章题不断链。

需要同步的调整（编者判断）：
- **9–11 章定位**：9 章保留请求路径，先修中第 8 章的依据从「Electron IPC 背景」变为「Runtime 概念」，建议保留先修但改写 9 章开头使其自足；Electron 最小背景（桌面主进程承载 Runtime、preload 暴露 API）收进 9 章一段，保住 L01 排查路径与 research/01 的观察路径。10 章（会话身份）、11 章（恢复）定位不变。
- **38 章先修**：第 8 章失去原依据（部署拓扑不再依赖 Electron 进程边界），建议改为 9/10/12 章（M4）。
- **第三篇定位句**：index.md:30「沿一次用户操作追踪进程边界、调用和状态」不再贴合新 8 章，需改写（L3）。
- **先修增列**：19/17/24 章先修建议增列第 8 章；L01 章节列的第 8 章引用按新焦点调整，L07 建议增列第 8 章。
- **术语表**：Runtime/Dispatch/Request ID 主讲调整，新增 consumer_generation/depth/worktree 条目（M3）。

### 维度 5　交叉链接与术语 —— 完整，一处不对称

事实（脚本独立复核，与 STATUS「篇文件名与篇名对齐」节声称一致）：
- 31 个 Markdown 文件、488 条相对链接与锚点，**0 失效**；改名后无旧文件名残留。
- field-guide 17 问、glossary 24 术语，数量与 STATUS 一致；术语主讲目标全部可达。
- 唯一不对称：第 1 章正文引 L09/L11（01-cognition.md:38），但两条的「章节」列未含第 1 章（field-guide.md:97,125）。低严重度（L1）。
- 术语缺口：worktree（12 章主讲）无条目；新 8 章概念需补（M3）。

### 维度 6　读者三入口 —— 都能走通

- **系统学习**：index 篇序＋先修图，多入口不强制线性，可走通。
- **按症状**：17 问覆盖连接/并行判断/交接/隔离/卡就绪/收件箱/失联/并发/合并失败/重启/假完成/回退/远程/Bot 记忆/定时/交付/事件过滤；每条有行动、证据、章节，并链到 labs 与 research。可走通。
- **动手**：labs 已复现起点（4 项过/13 项中 6 项失败/`shipping=6.0 total=106.0`）、跨文件冲突、Bots Git 时间窗均真实执行过；Orca 实机实验为设计未执行，标注诚实。可走通。措辞建议按新取证口径调整（L2）。

### 维度 7　缺口 —— 对照 PROJECT.md 读者学习结果表

事实：四类读者结果均有章节承接——首次接入（4–7）；一人负责多并行任务（1–2/12–13/18/20/23–24）；质量与交付负责人（42/24–26/23）；研究或扩展 Orca（9–11/17/25＋固定提交源码链接）。

未交付的承诺与缺口：
- **模板库与技术参考页**：PROJECT.md:27–28 与 index.md:117 承诺，目前无文件无章节（index 自注「随正文补齐」）。已知缺口而非断点（M5）。
- **代码评审方法**：Addy code-review-and-quality 的检查标准（research/03-skills.md:28）无主讲章；交付路线「测试与评审」指向 23/40，但 23 章讲集成验收、40 章讲同名案例复演（M2）。
- **consumer_generation/depth/熔断细节**：现无覆盖，新 8 章填补。
- **真实上线与成本数据**：44 章为隔离演练、28 章教方法留缺测，与用户「不实跑取证」口径一致，属诚实边界而非结构缺口。

## 三、第 8 章重设计源码核验

基线 `references/orca/` v1.4.323（只读，未跑测试）。证据路径相对 `references/orca/`。

| 提案声称 | 核验结果 | 证据与修正 |
| --- | --- | --- |
| coordinator-runtime-contract.ts 划定协调者/Runtime 边界 | 部分成立 | 文件在 `src/main/runtime/orchestration/coordinator/coordinator-runtime-contract.ts`；`CoordinatorRuntime`（12–50 行）是**终端宿主能力抽象**，不是 RPC 服务整体。协调者决策成立（`coordinator.ts:232–309` `dispatchReadyTasks`）；校验在 RPC 准入层（`run-scope.ts:152`、`worker-report-admission.ts:54`），记录在 DB 层（`dispatch-context-store.ts:37`），协调者循环自己也写库（`coordinator-task-dispatch.ts:95/168`）。「Runtime 校验/记录/路由」不能全归合同文件 |
| PR #9925 设计边界 | 上游事实，非源码事实 | 本地源码/文档 grep 9925 无命中；api.github.com 核验 PR 存在（2026-07-27 合入），Design boundaries 列自动放置/自动重试/集成跟踪等在边界外。写作时归「作者动机/上游说明」，不得标为源码事实 |
| tasks 与 dispatch_contexts 两表分存 | 成立，需补配套表 | `create-graph-tables-sql.ts:152–172`（tasks，状态 pending/ready/dispatched/completed/failed/blocked）、178–233（dispatch_contexts，`retry_of_dispatch_id`:193、`depth`:215、`consumer_generation`:216–218、状态含 circuit_broken:207–208）。一次尝试另在 `worker_dispatches`（`create-core-tables-sql.ts:154–172`）与 `worker_terminal_resources`（178–212）各有一行，用 dispatch_id 关联，两套状态不可混用 |
| Run/Task/Dispatch/Request 四标识 | 成立 | `runs.id`（core:5）、`tasks.id`（graph:152）、`dispatch_contexts.id`（graph:178）、`mutation_receipts` 复合键 caller_fingerprint+request_id（core:106–116）。Request ID 是二元组；`orchestration-records.ts:266` TaskRow、284 DispatchContextRow、299 Attempt identity 注释 |
| ready→认领→放置启动→报告→结算 单链 | 部分成立 | 实为**三套状态机联动**：TaskStatus（records:24）、DispatchStatus（records:26）、WorkerDispatchState（`worker-dispatch-state.ts:2–11`：starting/ready/start_unknown/failed/succeeded/stopping/stop_unknown/stopped/abandoned）。无 claimed 状态，认领是启动保留校验（`task-start-claim.ts:21/179–187`）；链路 claimTaskForStart→createStartingWorkerDispatch（`worker-dispatch-start.ts:30`）→placeWorkerAgent（`local-worker-start.ts:147`）→settleWorkerReport（`worker-report-settlement.ts:66`）→updateTaskStatus（`task-status-transition.ts:17`） |
| 八项隔离协同机制 | 全部成立 | worktree（`orchestration-worker-specs.ts:13`、`worktree-cow-add.ts:25`）；inbox（messages 表 core:23、idx_inbox core:53、`mailbox-consumer.ts:15`）；决策门（decision_gates graph:241–252，与 ask/reply 问题线程是两套）；depth 默认上限 4（`nested-worker-depth.ts:13`，校验 `dispatch-creator-evaluation.ts:95–114`，错误码 nested_worker_depth_exceeded；records:313 注释：根协调者的 worker 深度为 1，持久化行不为 0）；consumer_generation 围栏（`worker-dispatch-authority.ts:78`、`mailbox-consumer.ts:39–44` 抛 consumer_fenced）；retry-of（graph:193、`task-start-claim.ts:93–135`，follow_up 另义）；熔断阈值 3（`dispatch-circuit-breaker.ts:1`，落库 circuit_broken，连续启动失败口径、Worker 自报失败不计入）；abandon（`worker-dispatch-abandon.ts:14`，不保证杀进程） |

**总评（编者判断）**：四节设计主线站得住，重设计成立。落盘前必须收紧四处：角色分工表述、补两张配套表、状态机画成三套联动、PR #9925 归上游说明；另按 H3 与 19 章划界。`orchestration-records.ts` 关键行号（266/284/299/314/316）已在本机对照源码抽查确认。

## 四、问题清单（定位｜严重度｜建议）

**高**
- **H1** 现行第 8 章 Electron 焦点脱离核心｜03-architecture.md:7–29、index.md:30、PROJECT.md 读者表｜按重设计替换（方向已核验成立）。
- **H2** 重设计提案四处事实放大｜见第三节表｜落盘前按修正写，否则违反 EDITORIAL 事实核对第 1/5 条（区分实现事实与作者动机）。
- **H3** 第 8 章③与第 19 章时序图重复｜05-orchestration.md:105、research/01-architecture.md:11–27｜8 章拥有规范图与状态机，19 章改标注证据与异常分支；19 章未写，现在调整成本最低。

**中**
- **M1** 第 2 章复述第 1 章｜01-cognition.md:90–92 vs 96–118｜第 2 章定位为可复用判断清单/决策表，不复述论证。
- **M2** 评审方法无主讲章｜index.md:111、research/03-skills.md:28｜在 23 或 40 章增评审标准一节，或明确 7.3 扩写方向。
- **M3** 术语表缺口与主讲调整｜glossary.md｜补 worktree/consumer_generation/depth；Dispatch/Request ID/Runtime 概念主讲改 8 章（操作主讲保留 24/25/9）。
- **M4** 38 章先修失据＋配对服务器前置概念｜08-extensions.md:37、03-architecture.md:71、06-governance.md:41、07-bots.md:107｜38 先修改 9/10/12；概念首现处加一句指向 38 章。
- **M5** 模板库/技术参考页未交付｜PROJECT.md:27–28、index.md:117｜PLAN 阶段 4 显式列项；先从 18/43/44 章抽任务卡/交接单/发布演练单成最小模板集。

**低**
- **L1** L09/L11 章节列缺第 1 章｜field-guide.md:97,125｜补列，或在 EDITORIAL 注明正文引用可单向。
- **L2** 「待实测」措辞与新取证口径不一致｜field-guide.md:25,85、labs/README.md:30｜改为「读者练习设计，本书未实测」，避免暗示作者将补测。
- **L3** 第三篇定位句过时｜index.md:30｜改写为「调度核心＋请求路径＋可恢复状态」。
- **L4** 恢复分层缺互链｜03-architecture.md:91–103｜11 章加一句与 8 章②/25 章的分层链接。

## 五、落盘建议清单（待用户确认，本轮未执行）

A. 第 8 章按修正后四节重写（03-architecture.md）。
B. 第 19 章提纲：时序图练习改证据标注，先修增第 8 章（05-orchestration.md）。
C. index.md：第 8 章题、第三篇定位句。
D. 第 9 章开头自足化＋最小 Electron 背景段；第 38 章先修改 9/10/12。
E. field-guide：L09/L11 补第 1 章；L01 第 8 章引用调整；L07 增第 8 章。
F. glossary：补三条目、调整主讲。
G. 第 2 章重定位；23 或 40 章增评审标准节。
H. field-guide/labs「待实测」措辞统一。
I. 模板库最小集（新文件，位置待定）。
J. 17/24 章先修增第 8 章（可选）。

本轮已执行：仅新增本报告与 STATUS.md 评估记录；book/ 未改。

## 附：核验方法与局限

- 链接检查：Python 脚本遍历 31 个 md（排除 references/），解析相对链接与显式/标题锚点，488 条 0 失效；field-guide/glossary 对称性同脚本核对。
- 源码核验：独立核验代理在 references/orca/ v1.4.323 只读完成，未改文件、未跑测试；orchestration-records.ts 关键行号已在本机二次抽查确认。
- PR #9925 经 api.github.com 核验，属上游事实；本地源码无该编号引用。
- 未复跑任何实验；既有实验记录沿用 labs/ 与 research/VERIFICATION.md（26 项编排测试、8 项 Bots 测试、本地 Git/Python 练习）。