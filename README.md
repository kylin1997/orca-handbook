# Orca Handbook：多智能体协同编程工程实践

一个开发者同时指挥几个编码 Agent 时，怎样拆分需求、安排并行工作、处理失败，最后交付一份经过验证的代码？

本项目围绕 [stablyai/orca](https://github.com/stablyai/orca) 编写中文工程手册。**当前基线为 Orca v1.4.323**，2026-12-26 核对。[六份调研报告与版本登记](research/README.md)记录了本轮研究结果。继续工作先读 [STATUS.md](STATUS.md)。

## 项目导航

| 要做的事 | 入口 |
| --- | --- |
| 确认读者、需求、成书目标与已定事项 | [项目约定](PROJECT.md) |
| 查看九篇 45 章的分节提纲、练习和资料 | [全书三级目录](book/index.md) |
| 创建 Bot、排查定时任务与核对权限 | [Bots 专篇](book/07-bots.md) · [实验](labs/bots.md) · [运行机制](research/06-bots.md) |
| 从需求澄清走到评审、发布和复盘 | [交付路线](book/index.md#delivery) |
| 按故障现象查实验，核对术语 | [工程问题索引](book/field-guide.md) · [术语表](book/glossary.md) |
| 排定工作顺序，判断各阶段是否完成 | [执行计划](PLAN.md) |
| 查证 Orca 机制、定位原文与源码 | [调研与证据索引](research/SOURCES.md) |
| 按 pstack 调研、写稿、审校中文 | [编写规范](EDITORIAL.md) |
| 查实验矩阵、重现实验起点 | [工程实验室](labs/README.md) |
| 在新会话中接续工作 | [协作说明](AGENTS.md) |

## 本地使用

Markdown 是本项目的源文件，可直接在编辑器里阅读。`book/` 放面向读者的内容，`research/` 保留调查过程和证据，`labs/` 放可复现实验。项目根目录记录编写约定与进度。

在仓库根目录运行以下命令，检查首个练习的基础行为。使用 Python 3.10 或更高版本，无需安装第三方包。

```bash
cd labs/parcel-lab
python3 -B -m unittest -v test_baseline
```

预期 4 项通过。完整验收集故意包含待修复的用例，操作前先读[练习说明](labs/parcel-lab/README.md)。
