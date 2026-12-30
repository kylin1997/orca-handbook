# 调研与证据索引

## 研究基线

[Orca Bots 调研](06-bots.md)收录触发、会话分派、结果投递与权限边界的固定版本引用。


2026-12-26 核对[最新稳定发布与资料版本](README.md)。本轮读取了 [stablyai/orca 源码快照](https://github.com/stablyai/orca/tree/d0ea8932dcc60124d16507afa9c7b3b31a541d27)，提交为 `d0ea8932dcc60124d16507afa9c7b3b31a541d27`。[package.json](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/package.json#L3) 标注版本 `1.4.323`。以下记录对应这个提交。真实桌面构建和模型运行结果另行记录。

| 证据种类 | 取材与判定 |
| --- | --- |
| 官方定义 | [官方文档](https://orca.dev/docs)、仓库文档、同版 CLI 指南。能说明产品如何描述一个概念 |
| 实现事实 | 固定提交中的 CLI 规格、处理函数、持久化逻辑及测试。标清看到的是接口声明还是执行路径 |
| 设计动机 | [历史提交](https://github.com/stablyai/orca/commits/main/)、[PR 讨论](https://github.com/stablyai/orca/pulls)、[Issues](https://github.com/stablyai/orca/issues) 和[版本记录](https://github.com/stablyai/orca/releases)。引用作者原话或可定位的说明 |
| 实验观察 | 记录版本、主机、条件、命令、退出码、输出和复现方法。只报告实际运行过的范围 |
| 编者分析 | 写清前提、证据、推断及可能推翻判断的反例 |

文档与实现不一致时，先记录差异，再核对相同版本的程序、帮助文本和执行结果。外部 Issue 是排查线索。写成确定行为前要核对版本和触发条件。

## 已核对的主线问题

下表列出官方定义和实现依据。[专项测试](VERIFICATION.md)覆盖部分本地行为，桌面端实测待补。

| 问题 | 当前可以支持的结论 | 固定版本证据 |
| --- | --- | --- |
| 谁有权决定下一次派工？ | Run 保存命名空间与收件箱。内置指南要求协调者在被唤醒时查就绪任务并启动 Worker | [核心模型](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx#L32) · [协调循环](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/coordinator-loop.md#L7-L15) |
| 旧教程中的 `orchestration run` 还能启动编排吗？ | 此版文档说明旧命令没有执行效果。显式任务图使用 `run-create`、`task-create`、`worker-start` | [退役说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx#L18-L22) · [CLI 规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts) |
| 新建子工作区从哪里开始？ | `worker-start` 的新建模式默认使用仓库基准分支。要基于其他提交，显式指定 `--base-branch` | [Worker 参数约定](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-worker-specs.ts#L57) |
| 报告完成就能合并吗？ | 检查任务可以成功执行并报告测试失败。若后续操作取决于结果质量，协调者需读报告并做决定 | [任务规格指导](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration.md#L187-L193) · [Worker 契约](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx#L164) |
| 如何查看邮件又避免消费它？ | 默认 `check` 会处理返回的一批消息。仅观察时使用 `--peek`，回查已处理邮件使用 `inbox` | [命令与消息语义](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts#L70) |
| 超时是否能直接重启？ | 单凭超时无法证明进程已退出。先看 Worker 状态、历史派发与原请求回执，区分重放请求和新一次尝试 | [恢复指南](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md) |
| 工作区配置从哪里读？ | 本地 Git 工作区的启动脚本和默认标签读取新工作区的配置。共享目录规则与复制规则读取主检出目录 | [配置来源表](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/orca-yaml.mdx#L61) |
| Orca 的整体架构有官方说明吗？ | 贡献者文档给出进程拓扑图、进程职责表与一次调用的端到端走查：runtime 拥有一台机器上的项目、工作区、终端与 Agent，应答同一套 RPC；桌面与 orcad 都宿主 runtime，CLI、手机和其他电脑是客户端 | [官方架构文档](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/ARCHITECTURE.md) |
| 四类标识与三套状态落在哪些表？ | runs、tasks、dispatch_contexts、mutation_receipts 分别保存 Run、Task、Dispatch、Request（主键 caller_fingerprint＋request_id）；一次尝试另在 worker_dispatches（九值状态）与 worker_terminal_resources 各一行；TaskStatus 六值、DispatchStatus 五值、WorkerDispatchState 九值；嵌套深度默认上限 4 | [核心建表 SQL](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/schema/create-core-tables-sql.ts#L107) · [任务图建表 SQL](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/schema/create-graph-tables-sql.ts#L152) · [嵌套深度默认值](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/shared/orchestration/workers/nested-worker-depth.ts#L9) |

## 源码复查路线

1. 从 [Worker 启动入口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/worker/worker-start-method.ts#L61) 追踪 `startWorker`、`prepareWorkerStart` 和 `startLocalWorker`，标出工作区创建、就绪确认和记录写入的顺序。用测试核对启动中断发生在哪一步。
2. 从 [Run 作用域检查](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/runs/run-scope.ts) 与 [run-use](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts#L29) 追踪协调者绑定和接管。查旧协调者继续操作时的具体错误。
3. 从 [技能入口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/skills/orchestration/SKILL.md) 对照[内置操作指南](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration.md)。进入可运行环境后核对 `orca skills get orchestration --full`。Linux 的命令名查[平台说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/reference.mdx#L10)。
4. 核实设置入口。[编排文档](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx#L12-L16) 同时提到实验开关和暂时不可用的面板，[设置组件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/renderer/src/components/settings/orchestration/OrchestrationPane.tsx) 提供技能安装等配置。要用实际构建验证可见条件与入口，再写安装步骤。
5. 对照[官方首次会话教程](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/first-session.mdx)，查清独立 worktree 并行与受监管 Worker 的差别。复现一例同一任务重试，记录 Task ID、每次 Dispatch ID、工作区和最终提交。

## 历史记录和当前资料差异

- [编排设计 PR #9925](https://github.com/stablyai/orca/pull/9925) 记录了协调者与运行时的分工。后续修复汇总在[编排研究](02-orchestration.md)。
- [问题 #58027](https://github.com/stablyai/orca/issues/58027)描述了启动中再次使用相同名称会出现第二个工作区。[PR #81407](https://github.com/stablyai/orca/pull/81407)选择返回警告。查到同名工作区时，先比对 Dispatch 和提交，防止误判为同一份运行。
- 本版编排文档第 12 至 16 行的实验开关说明与设置入口存在歧义。源码能证明设置页有 Orchestration 项，无法仅凭它承诺某个安装包的具体界面。实机确认前，教程先引导读者核对 CLI 连接与版本。
- 需要区分产品历史与当前行为。例如早期 PR 中的 setup 默认值已经演变，当前按对应版本的 Worker 参数说明和目标仓库策略核对，避免直接套用历史摘要。

## 参考手册与外部资料

- [阿里云手册的项目组织](https://github.com/aliyun/ai-agent-handbook/blob/d7ba32eaa08dd084920e7c14bc7b1394a6288b18/README.md)、[多 Agent 编排章](https://github.com/aliyun/ai-agent-handbook/blob/d7ba32eaa08dd084920e7c14bc7b1394a6288b18/03-run/%E7%AC%AC%2011%20%E7%AB%A0%E3%80%80Multi-Agent%20%E5%8D%8F%E4%BD%9C%E4%B8%8E%E7%BC%96%E6%8E%92.md)、[问题库样例](https://github.com/aliyun/ai-agent-handbook/blob/d7ba32eaa08dd084920e7c14bc7b1394a6288b18/problems/q17-single-agent.md)、[研发实践案例](https://github.com/aliyun/ai-agent-handbook/blob/d7ba32eaa08dd084920e7c14bc7b1394a6288b18/06-case-study/%E7%AC%AC%2025%20%E7%AB%A0%E3%80%80%E7%A0%94%E5%8F%91%E6%95%88%E8%83%BD/%E7%BB%84%E7%BB%87%E5%8D%8F%E4%BD%9C%EF%BC%9A%E5%A4%9A%20Agent%20%E7%BB%84%E6%88%90%E7%A0%94%E5%8F%91%E5%B0%8F%E9%98%9F%EF%BC%8C%E6%8F%90%E5%8D%87%E4%BA%A4%E4%BB%98%E6%95%88%E7%8E%87.md) 用于对照学习路径、写作深度和查阅方式。
- [Cursor pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md) 的用途和版本化技能链接见[编写规范](../EDITORIAL.md)。
- 按选题查 [Git worktree](https://git-scm.com/docs/git-worktree)、[Electron](https://www.electronjs.org/docs/latest/)、[Codex](https://github.com/openai/codex)、[Anthropic Engineering](https://www.anthropic.com/engineering)、[MCP](https://modelcontextprotocol.io/) 与 [A2A](https://a2a-protocol.org/) 的原始资料。
- 需要比较协作方式时再研究 [Vibe Kanban](https://github.com/BloopAI/vibe-kanban)、[Claude Squad](https://github.com/smtg-ai/claude-squad) 和 [Agent Orchestrator](https://github.com/ComposioHQ/agent-orchestrator)。比较时统一任务、环境和验收标准。

后续每条调研记录保留问题、适用版本、结论、证据链接、验证范围、相反证据与下一步。涉及运行数据时链接到对应实验。
