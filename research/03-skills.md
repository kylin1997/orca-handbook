# Skills 工程研究：一次问清一个决定

**版本**　2026-12-26 核对。Addy Osmani agent-skills 0.6.21，Matt Pocock skills 1.3.2（提交 `688f28b1fffc`），Cursor pstack 0.15.51。使用情境为 Orca v1.4.323。[资料版本表](README.md)

“满 100 元免邮”看似只需把 `>` 改成 `>=`。如果购物车原价 105 元，使用 10 元券后，是否还免邮？如果输入只有一个金额参数，谁提供折扣后的数值？这两问会影响接口、归属和测试边界。先解决第一问，再决定是否需要第二问。

## 访谈节奏取决于技能实现

Matt 的 `grill-me` 入口会调用 `grilling`。后者先把问题画成决策树，一轮提出当前前提已满足的所有问题，为每题附推荐答案。用户回答后再算下一轮。能从仓库查清的事实由执行者去查。`grill-with-docs` 组合了 `grilling` 和 `domain-modeling`。[入口](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/grill-me/SKILL.md) · [访谈规则](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/grilling/SKILL.md) · [文档模式](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/grill-with-docs/SKILL.md)

Addy 的 `interview-me` 明确要求一次问一题，同时给出当前猜测。课程采用用户指定的一次一问节奏，同时借用 Matt 的决策树记录未决分支。以下为课程组合方案。[访谈步骤](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/interview-me/SKILL.md#L53)

| 当前已知 | 这一轮只问 | 回答如何改变后续工作 |
| --- | --- | --- |
| 代码只接收一个整数分 | 判断免邮时用折前还是折后金额？建议折后 | 如果折后，查现有调用者是否已经扣券 |
| 调用者能提供折后金额 | 恰好 100 元是否免邮？建议包含等号 | 将 9999、10000、10001 分写成三个断言 |
| 阈值已定 | 报价是否保留两位小数？建议固定两位 | 验证 0、5 分和末尾零，并确立 CLI 输出格式 |

这张表模拟访谈。包裹练习已明确阈值和显示格式，实际课堂直接读取 README。折扣问题仅用来演示未知分支，练习代码没有优惠券逻辑。

## 每一步保留一个明确的交接物

| 阶段 | 采用的方法 | 下一位执行者要拿到什么 |
| --- | --- | --- |
| 确定需求 | Matt [to-spec](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/to-spec/SKILL.md)，对照 Addy [spec-driven-development](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md) | 一份确认过的规格，含问题、规则、边界、测试策略与未决事项 |
| 划分工作 | Matt [to-tickets](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/to-tickets/SKILL.md) 切纵向功能，Addy [planning-and-task-breakdown](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/planning-and-task-breakdown/SKILL.md) 查依赖 | 每张任务卡的验收条件、涉及文件、阻塞项、是否需要人做决定 |
| 写代码 | Addy [test-driven-development](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/test-driven-development/SKILL.md) | 能重现缺陷的失败测试、最小修改和同一测试通过的记录 |
| 评审 | Addy [code-review-and-quality](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L22) | 按正确性、可读性与简洁性、架构、安全、性能检查，给出复现和影响 |
| 发布 | Addy [shipping-and-launch](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/shipping-and-launch/SKILL.md#L110) | 候选版本、逐步放量方案、停止条件、回退版本、观察信号和负责人 |

规格和任务拆分可能触发外部工单发布。课程练习把产物写入本地 Markdown，明确指定不创建远程工单。两套技能都能写规格时，选一套负责成稿，另一套用于检查缺项，避免两个文档分别决定运费规则。

## Poteto 的验证方法怎样进入课堂

中文站提供作者文章的译文。以下为基于译文的教学设计。原文地址来自译站标注，未逐段对照英文原文。

- 《可信的循环》讨论验证如何限制并行工作。课堂上先让两位执行者都能运行同一条报价命令，记录输入、输出与退出码，再比较并行结果。[译文](https://pstack.ganhai.cloud/from-poteto/loops-you-can-trust-zh/) · [原文地址](https://x.com/poteto/status/2069824386283319343)
- 《完整指南》上篇介绍把可调用的工具与功能地图交给 Agent。可把“运输费用”映射到 `check_a`，把“报价展示”映射到 `check_b`，把用户入口映射到 `order.py`。每个入口都写出预期输出。[译文](https://pstack.ganhai.cloud/from-poteto/complete-guide-pt-1-zh/) · [原文地址](https://x.com/poteto/status/2094457600259842065)
- 下篇讨论调研、规划和原型。遇到“金额格式化能否直接用浮点除法”时，用一个跨精度边界的整数做小实验，再决定实现。具体反例见[交付研究](04-delivery.md)。[译文](https://pstack.ganhai.cloud/from-poteto/complete-guide-pt-2-zh/) · [原文地址](https://x.com/poteto/status/2097732320606507506)

## 编写工具与课程运行时

项目本地安装的是 Cursor 官方 pstack 的技能目录。Codex 能发现这些文件。不同宿主的技能调用、模型选择和插件钩子各自实现。课程中实际接入前，先在目标 Agent 中确认技能名和版本，再让它生成一份本地任务卡，核对有没有误发工单、漏掉验收命令或自行扩大工作范围。本轮对 Matt 和 Addy 做了源码调研，宿主运行兼容性仍待实测。
