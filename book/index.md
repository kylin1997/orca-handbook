# Orca Handbook 全书三级目录

**研究版本**　Orca v1.4.323，2026-12-26 核对。[配套技能版本](../research/README.md)

九篇共 45 章。点击章名查看读者问题、先修章节、分节提纲、图表设计、练习及验收依据。当前交付的是写作提纲，正文与实验进度见[项目交接](../STATUS.md)。

- **第一次用 Orca**　从[安装与连接](02-getting-started.md#ch4)走到[第一次评审](02-getting-started.md#ch7)，再检查[工作区隔离](04-workspaces.md#ch12)。
- **遇到故障**　从[工程问题与实验索引](field-guide.md)按现象定位。对 Run、Task 和派发的区别没把握时，先查[术语表](glossary.md)。
- **从需求走到发布**　按下方的[交付路线](#delivery)准备规格、测试记录、候选版本与回退方案。

## 第一篇　认知

读者先建立 Orca 的心智模型——它是什么、核心概念与整体架构，再决定手上的任务是否值得拆开。

1. [为什么需要多个 Coding Agent](01-cognition.md#ch1)
2. [哪些任务交给单个 Agent 更合适](01-cognition.md#ch2)
3. [开发者、编码 Agent、Orca 和 Git 各管什么](01-cognition.md#ch3)

## 第二篇　入门

读者能在一个本地仓库里完成第一次可回退的改动。

4. [安装桌面端并验证 CLI 连接](02-getting-started.md#ch4)
5. [接入 Claude Code 与 Codex，确认账号、运行位置和权限](02-getting-started.md#ch5)
6. [从已有仓库创建工作区，启动第一个会话](02-getting-started.md#ch6)
7. [阅读 Diff、批量反馈、提交和发起评审](02-getting-started.md#ch7)

## 第三篇　架构

沿调度核心与一次请求路径，理解数据流、状态机、所有权、故障域与可恢复状态。

8. [技术架构深潜：数据流、状态机、所有权与故障域](03-architecture.md#ch8)
9. [CLI 请求怎样到达 Runtime](03-architecture.md#ch9)
10. [终端、结构化会话与 Agent 身份](03-architecture.md#ch10)
11. [退出和重启后，哪些状态还能恢复](03-architecture.md#ch11)

## 第四篇　工作空间

读者能证明两个并行任务用的代码、依赖和数据各在哪里。

12. [Git worktree 的隔离范围和共享状态](04-workspaces.md#ch12)
13. [起始引用、父子工作区与分支关系](04-workspaces.md#ch13)
14. [用 `orca.yaml` 和 `.worktreeinclude` 准备环境](04-workspaces.md#ch14)
15. [端口、缓存、测试数据库和工作区回收](04-workspaces.md#ch15)

## 第五篇　编排

以两个并行修复和一次集成验收为线索，回答谁在做决定、谁负责执行、怎样确认结果。

16. [选择协作方式，比较独立会话、单向交接和受监管任务](05-orchestration.md#ch16)
17. [Coordinator 如何绑定 Run，谁能接管](05-orchestration.md#ch17)
18. [从需求写出 Task 规格，约定修改范围和验收证据](05-orchestration.md#ch18)
19. [Orca 是如何调度一个 Worker 的](05-orchestration.md#ch19)
20. [依赖图与就绪任务，谁决定下一次派工](05-orchestration.md#ch20)
21. [进度、提问、回复和收件箱的消费规则](05-orchestration.md#ch21)
22. [决策门、权限请求和人工介入](05-orchestration.md#ch22)
23. [读懂 `worker_done`，汇总多个分支并验证集成结果](05-orchestration.md#ch23)

## 第六篇　工程治理

当任务停滞或结果出错时，读者能从现场证据选择下一步。

24. [从任务、派发、消息和提交还原执行过程](06-governance.md#ch24)
25. [超时、失联、重试和熔断](06-governance.md#ch25)
26. [停止、释放、保留与清理的区别](06-governance.md#ch26)
27. [治理与安全：信任、权限、隐私、备份与审计](06-governance.md#ch27)
28. [量化交付时间、模型用量、人工介入和返工](06-governance.md#ch28)

## 第七篇　Orca Bots 与自动化研发

从一份可对照 Git 历史检查的日报开始，逐步加入定时预检、外部事件、Worker 交接和人工审批。可先读[专项调研](../research/06-bots.md)，或直接做[隔离实验](../labs/bots.md)。

29. [认识 Orca Bots](07-bots.md#ch29)
30. [创建并运行第一个 Bot](07-bots.md#ch30)
31. [Bot 的触发机制](07-bots.md#ch31)
32. [Bot 的上下文与执行环境](07-bots.md#ch32)
33. [Bot 与多 Agent 协作](07-bots.md#ch33)
34. [Bot 的运行机制与源码解析](07-bots.md#ch34)
35. [无人值守任务的工程治理](07-bots.md#ch35)
36. [Bot 实战案例](07-bots.md#ch36)

## 第八篇　扩展

读者能选择执行主机、接入工具，并判断自动化适合承担的工作。

37. [用 CLI、Skills 和 MCP 连接已有开发流程](08-extensions.md#ch37)
38. [在本机、SSH 目标和远程 Orca Server 之间选择](08-extensions.md#ch38)
39. [沿一个小改动了解 Orca 本地开发、测试和贡献流程](08-extensions.md#ch39)

## 第九篇　实践

每个案例保留需求、原始现场、改动、证据与复盘。真实项目注明出处，教学案例注明构造条件。

40. [使用 Orca 并行完成一个真实开发需求](09-practice.md#ch40)
41. [让两个 Agent 独立实现同一需求，比较结果并择一交付](09-practice.md#ch41)
42. [多个分支单独通过，合并后失败，如何定位责任改动](09-practice.md#ch42)
43. [交接一项跨会话的长期任务，恢复现场并决定是否继续](09-practice.md#ch43)
44. [候选版本的发布、观察与回退](09-practice.md#ch44)
45. [把一次交付复盘写回工程](09-practice.md#ch45)

<a id="delivery"></a>

## 交付路线

[第 40 章](09-practice.md#ch40)以 [Issue #58027](https://github.com/stablyai/orca/issues/58027) 和 [PR #81407](https://github.com/stablyai/orca/pull/81407) 为起点。同名 Worker 已经在跑，再启动一个，该拒绝还是提醒？先把自己选择的行为写成测试，再读上游的取舍。以下分工是课堂重演，公开记录只能证明上游讨论和改动。

| 步骤 | 要交给下一位读者的材料 | 去哪里学 |
| --- | --- | --- |
| 澄清需求 | 按 Matt 的决策树逐题确认。先问“同名是否一定表示重复工作”，再决定合法并行时如何处理。一次只问一题是本课约定 | [规格](05-orchestration.md#ch18) · [技能原文与适配](../research/03-skills.md) |
| 拆分与派工 | 用 Addy 的计划方法列出修改范围、先后关系和失败用例。给每项任务指定唯一的改动负责人 | [启动](05-orchestration.md#ch19) · [依赖](05-orchestration.md#ch20) |
| 测试与评审 | 按 Poteto 的做法独立复核。带回提交、失败前后的测试输出，以及另一个仓库中同名任务的反例 | [集成](05-orchestration.md#ch23) · [复演](09-practice.md#ch40) |
| 发布与回退 | 用 Addy 的发布检查表记录候选提交、基线、停发条件和回退后的验证。缺少授权时只做本地演练 | [发布](09-practice.md#ch44) |
| 复盘 | 留下一条可重跑的回归用例，标明它能拦下哪次误判 | [复盘](09-practice.md#ch45) |

## 配套资料

[问题索引](field-guide.md)和[工程实验室](../labs/README.md)供排查与复现。[术语表](glossary.md)和[源码地图](../research/01-architecture.md)供核对实现。模板库与完整技术参考页随正文补齐。
