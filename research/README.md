# 调研报告与版本登记

**核对日期为 2026-12-26（UTC）。手册采用当日 GitHub 最新稳定发布 Orca v1.4.323。** 以下是六份研究稿及可复核材料。

| 研究问题 | 报告 |
| --- | --- |
| 为什么任务已派发，侧栏还没有会话？ | [一、架构与源码地图](01-architecture.md) |
| 谁选择下一次派工，超时后能否重试？ | [二、编排、通信与恢复](02-orchestration.md) |
| 一次问一题和遍历决策树怎样配合？ | [三、Skills 工程](03-skills.md) |
| 两份各自通过测试的改动能否发布？ | [四、端到端交付与反例](04-delivery.md) |
| 同一个问题怎样组织成原理、操作页和实验？ | [五、Handbook 编写研究](05-handbook.md) |
| Bot 的计划为何跳过，执行时能访问什么？ | [六、Orca Bots 运行机制](06-bots.md) |

源码和文档位置见[证据索引](SOURCES.md)。专项测试的复现步骤与覆盖范围见[验证记录](VERIFICATION.md)。

## 版本选择

研究副本存放在仓库内 `references/`（已加入 `.gitignore`，不进版本库）。Orca 源码于 2026-12-27 换机后从 `v1.4.323` 标签的源码归档解包到 `references/orca/`，已核对标签解引用的提交号与下表一致。归档含对应版本的源文件，历史记录从 GitHub 另查。下表本地路径相对仓库根目录；换机后尚未重建的资料标注「待重建」。

| 资料 | 使用版本和精确来源 | 本地路径 |
| --- | --- | --- |
| Orca | [v1.4.323 发行说明](https://github.com/stablyai/orca/releases/tag/v1.4.323)，[`d0ea8932dcc60124d16507afa9c7b3b31a541d27`](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/package.json#L3) | `references/orca/` |
| Cursor 官方 pstack | 官方源[plugin.json 0.15.51](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/plugin.json)（`3f7f415a493a0d5d42c8a178469f0146e8e7f6a1`，截至 2026-12-29 无变化）；实际安装取自镜像 [backnotprop/pstack](https://github.com/backnotprop/pstack) [`d15665c4`](https://github.com/backnotprop/pstack/commit/d15665c4fc8429eb8d2a365e9f669aad5217ec65)（2026-12-28），该镜像在官方文件上加入跨宿主模型映射等自有改写，见其 [MIRROR.md](https://github.com/backnotprop/pstack/blob/main/MIRROR.md) | `~/.agents/skills/`（用户级，平铺） |
| Addy Osmani agent-skills | [发布版 0.6.21](https://github.com/addyosmani/agent-skills/releases/tag/0.6.21)，[`702dac3bb2282d8c88c003acb15070e21331cd08`](https://github.com/addyosmani/agent-skills/tree/702dac3bb2282d8c88c003acb15070e21331cd08) | 待重建 |
| Matt Pocock skills | [最新发布 v1.3.2](https://github.com/mattpocock/skills/releases/tag/v1.3.2)，实际读取更新的默认分支[`688f28b1fffc493a91d0d92f4a41ec1a8a853194`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/package.json)，清单仍为 1.3.2 | 待重建 |
| 阿里云 AI Agent Handbook | [V1.0.0 发布页](https://github.com/aliyun/ai-agent-handbook/releases/tag/V1.0.0)，正文和问题库取更新的[`d7ba32eaa08dd084920e7c14bc7b1394a6288b18`](https://github.com/aliyun/ai-agent-handbook/blob/d7ba32eaa08dd084920e7c14bc7b1394a6288b18/README.md) | 待重建 |
| Poteto 文章 | [中文译站索引](https://pstack.ganhai.cloud/from-poteto/)，页面标注更新于 2026-11-19，按抓取日和下表摘要标识 | 待重建（原 `poteto.html` 与四份译文） |

### 为什么把 Orca 基线从 1.4.214 移到 1.4.323

GitHub 于 2026-12-25 17:04 UTC 发布 v1.4.323。核对时[默认分支快照](https://github.com/stablyai/orca/blob/a12febc7eda97804a1a78e12d59ca20a11a8bead/package.json#L3)的版本字段仍为 1.4.214。[发布提交](https://github.com/stablyai/orca/commit/d0ea8932dcc60124d16507afa9c7b3b31a541d27)包含版本号更新。读者安装的稳定版以发布标签为准。初次调查的 [545d30c](https://github.com/stablyai/orca/tree/545d30c78e5de638824659b06fb91e78c319e415) 快照未随换机迁移，需要比对时按该提交重新取得并放入 `references/`。

两次快照中，编排文档、协调循环和 Worker CLI 参数规格相同，启动处理、Run 身份检查和设置组件存在差异。正文已切到发布版链接。后续每次编写前先核对最新正式发布，若升级则重新检查源码锚点和相关实验，保留旧记录的测试版本。

### Poteto 译文快照

以下是原始 HTML 文件的 SHA-256 前 16 位，用于辨别网页修订。此站是非官方中文学习站。文章用来研究工作方法，产品行为另查对应版本代码。

| 译文或索引 | 本地文件 | 摘要前缀 |
| --- | --- | --- |
| [文章索引](https://pstack.ganhai.cloud/from-poteto/) | `poteto.html` | `9e252d3655d8c5bd` |
| [我怎么用 Cursor](https://pstack.ganhai.cloud/from-poteto/how-i-use-cursor-zh/) | `how-i-use-cursor.html` | `aaa7b1c102d4fd4b` |
| [可信的循环](https://pstack.ganhai.cloud/from-poteto/loops-you-can-trust-zh/) | `loops-you-can-trust.html` | `f4388cdf841b53e5` |
| [完整指南上篇](https://pstack.ganhai.cloud/from-poteto/complete-guide-pt-1-zh/) | `complete-guide-pt-1.html` | `c46f98dec0f6691b` |
| [完整指南下篇](https://pstack.ganhai.cloud/from-poteto/complete-guide-pt-2-zh/) | `complete-guide-pt-2.html` | `7592678227a3d93c` |

## 技能安装和使用

以下安装与发现记录来自原工作机：安装范围为手册项目的 `.agents/skills/`。从官方 pstack 0.15.51 拷贝了 60 个技能目录，`diff -qr` 比对一致。Codex CLI 0.172.0-alpha.2 在该仓库执行 app-server 的 `skills/list`，60 个均已发现且启用，错误列表为空。宿主发现文件不代表 Cursor 的专用模型、命令或钩子已在 Codex 验证。

2026-12-27 换机后核验、2026-12-29 更新：pstack 0.15.51 平铺安装于用户级 `~/.agents/skills/`，本次更新自镜像 `d15665c4`（2026-12-28）同步，60 个技能目录与上游 `diff` 一致，`pstack-LICENSE` 在位，poteto-mode、how、why、technical-writing、unslop、interrogate 逐一确认在位。较上次安装（镜像 `6bece8d5`，2026-12-16）实际变更为 poteto-mode 与 setup-pstack 两个 `SKILL.md`，新增 Cursor 之外宿主的模型映射说明（Claude Code 的 model/effort 分离、Hermes Agent 子代理映射）。该目录同时装有其他来源的技能，本次仅覆盖 pstack 的 60 个目录。项目内 `.agents/skills/` 未另行安装；Codex CLI 的技能发现未在本机重跑。当前会话直接读取技能说明，并按说明开展调查。

- `poteto-mode` 的 investigation 工作流用于限定问题、选证据和记录差异。`how` 用于只读调用链调查，发布版另行核对。
- `why` 查阅设计 PR、问题记录和合入提交。`technical-writing` 与 `unslop` 用于安排文档用途和中文审读。
- `interrogate` 在两个独立副本中寻找并复核交付反例。本轮用当前宿主的同模型审查，未做跨供应商对照。

技能目录是本地安装项。若换机器，在新检出的项目根目录确认 `.agents/skills` 尚未存在后，可把对应版本的 `cursor/pstack/skills` 复制到 `.agents/skills`，随附其 LICENSE。重新打开项目后检查实际技能发现结果。
