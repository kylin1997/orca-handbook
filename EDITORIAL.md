# 调研、写作与审校约定

## pstack 的用途

用户指定使用 Cursor 官方 pstack 调研、写作和去 AI 味。当前安装版本为 0.15.51（镜像 backnotprop/pstack `d15665c4`，2026-12-29 更新核对）。[上游说明](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md) · [安装与实际使用范围](research/README.md)

| 工作 | 技能或工作流 | 在本书中的用法 |
| --- | --- | --- |
| 组织选题 | [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/SKILL.md) | 把章节目标拆成可验证的问题，记录完成依据 |
| 只读调查 | [investigation](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/investigation.md) | 选用调查流程，先收集证据再形成结论 |
| 解释机制 | [how](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/how/SKILL.md) | 沿真实入口追踪调用方、状态读写、进程边界和返回结果 |
| 解释原因 | [why](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/why/SKILL.md) | 查引入和修改行为的提交、PR 讨论与后续回归。没有记录时明确标注推断 |
| 撰写文档 | [technical-writing](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/technical-writing/SKILL.md) | 先确定读者任务和文档类型，再写单篇内容 |
| 中文编辑 | [unslop](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/unslop/SKILL.md) | 删空话、僵硬句式和重复结论，保留条件、具体动作和可观察结果 |
| 技术质疑 | [interrogate](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/interrogate/SKILL.md) | 针对可运行的样例和设计寻找反例，保留复现记录 |

`investigation` 是 `poteto-mode` 的工作流。落地时记录安装来源、提交、宿主、技能发现结果和适配限制。区分读过说明、已安装、实际执行三种状态。

## 选择单篇文档的任务

| 类型 | 开头回答 | 完成条件 |
| --- | --- | --- |
| 教程 | 读者将亲手做出什么 | 从给定起点走到可观察结果，每一步给出检查方法 |
| 操作指南 | 遇到这个具体问题怎么办 | 条件分支清楚，读者能判断是否恢复 |
| 原理解释 | 为什么会看到这种行为 | 机制与设计取舍有出处，给出适用边界和反例 |
| 技术参考 | 这个命令或字段怎样使用 | 版本、参数、默认值、适用条件、返回结果和错误可查 |

同一主题需要多种读法时拆页互链。工程问题页按“问题现象、排查步骤、解决方案、验证方法、问题来源、延伸阅读”组织，附相关章节和适用实验。

## 书稿正文的文体

书稿正文是文章。章首不写「适用版本」行，也不写「读者问题／先修／类型」提示行；章末不放「资料／排查与实验」尾块。版本、核对日期和实测范围保留在 research/ 的版本登记与[进度交接](STATUS.md)，研究类文档的版本标注约定不变。提纲阶段可以保留脚手架，扩写为正文时按本约定移除，第 2、3 章及后续章节沿用。

文体参照[阿里云手册第 11 章](<https://github.com/aliyun/ai-agent-handbook/blob/d7ba32eaa08dd084920e7c14bc7b1394a6288b18/03-run/第 11 章　Multi-Agent 协作与编排.md>)（2026-12-27 经 GitHub API 核对固定提交原文）：开篇用连续散文交代问题和本章路线，小节标题承载论点，图表随文出现并配文字说明，结尾用小结段收拢判断。链接融入正文句子，指向问题库和实验记录的入口保持可达。

## 事实核对

1. 开始前记录研究对象、版本、平台与问题。来源优先级和样例见[证据索引](research/SOURCES.md)。
2. 写命令时注明谁在什么机器、哪个工作区、哪种 Shell 中执行。可复制的示例说明占位符从哪里取。产生写入的操作标清影响范围和恢复路径。
3. 图中每个组件、消息和状态采用源码中的实际名称。把可编辑的图源、图注和对应证据一起保存。
4. 成本或效率结论给出比较基线、测试条件、重复次数、失败样本和统计口径。没有测量数据时写明要验证的问题。
5. 引用上游的结论尽量给出固定提交和具体位置。读者能复核技术事实，也能看到作者动机与编者判断的区别。

## 去 AI 味的中文审校

读一遍每个段落，问“读者现在能做出哪项判断，或者能完成哪个动作”。删去缺少事实的开场、强行凑齐的并列项、营销词、翻译腔和换个项目名也成立的结尾。保留必要的数字、命令和细节。全文用同一个名字指代同一个对象。

**改写示例**

原句“Orca 强大的多智能体编排机制可以显著提升团队协作效率。”

改成“两个 Worker 分别提交代码后，在集成分支运行完整测试。单个 Worker 的测试只覆盖了它所在的分支。”

后一段给读者一个能执行的动作。若要讨论效率，另附同一需求在相同验收标准下的计时记录。
