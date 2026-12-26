# Bots 调研：一次定时任务怎样回到聊天

适用版本：Orca v1.4.323。核对日期：2026-12-26 UTC。依据为同版本官方文档与源码，以下沿一次预期运行解释机制。

[阅读第七篇](../book/07-bots.md) · [测试与未验证项](VERIFICATION.md)

## 谁接任务，谁改代码

Bot 在选定主机上有自己的目录、用途和记忆，使用该机已登录的 Agent。用户可以直接在 Home Chat 下任务，例如“每个工作日九点汇总等待我决定的事项”。聊天和定时任务无需登录 Orca 账号。Bot 可以自己回答，也可以承担 Coordinator 的职责。上游给它的指令要求把仓库调查、修改和测试交给 Worker，允许 `SOUL.md` 调整分工。新工作通常通过 `orca orchestration worker-start --worktree new-child` 在独立 worktree 展开。一次定时问答可以结束于 Bot 聊天，只有实际派发后才有 Worker 可追踪。[创建与前提](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#L9-L27) · [分工指令](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/bots/bot-preamble.ts#L47)

## 从九点钟到一条答复

1. **登记。** 用户在聊天里说明频率、任务和结果去向。Bot 的指令要求创建规则前用 `orca automations trigger-options --bot <name>` 查可用触发器。保存后可在 Bot 面板核对或暂停。以下假设已启用工作日规则，使用新会话执行，结果回到聊天。[指令](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/bots/bot-preamble.ts#L116) · [官方操作](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#L90-L95)
2. **到期。** 主机上的 `runDueAutomations` 检查开关、`nextRunAt` 与调度错峰时间。`runScheduledOccurrence` 取最近一次应运行的时刻，检查延误、目标及是否已有运行排队，然后创建记录并发起启动。对于普通周期任务，存储层按规则 ID、触发类型和 `scheduledFor` 查找已有记录；新记录初始为 `pending`。这个去重只覆盖运行记录，不能据此断言外部发帖只发生一次。[到期扫描](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-due-runs.ts#L32-L80) · [调度](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-trigger-runs.ts#L54-L105) · [去重条件](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/persistence/scheduling-automations/automation-run-operations.ts#L109-L145)
3. **执行。** Bot 分派器先监听会话事件，再调用 `sessions.startConversation`，把提示词、运行信息与代表谁执行的记录交给新会话。若规则指定现有聊天，分派器改向该聊天发消息。启动遭拒时，代码可生成 `automation-run-not-started` 卡片，带上原因。[消息路由与拒绝处理](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/bot-automation-launch.ts#L252-L324)
4. **收尾。** `watchAndDeliverBotRun` 等待本条消息对应的轮次结束，将结果交给配置的目的地。启动器再把返回的状态、输出快照或错误写入运行历史。可用 `orca automations runs --id <automationId> --json` 对照聊天答复。若答复只是“已派发”，后续代码交付还应查 Worker 的派发 ID、提交和集成测试。[等待与投递](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/bot-run-watch-delivery.ts#L45-L76) · [写回结果](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/dispatch/automation-launch-runner.ts#L211-L237)

## 主机离线和连接器事件

主机休眠时不能开始执行。恢复调度后，周期规则取最近一次应运行的时刻；超过宽限期及调度容差会记录 `skipped_missed`。另一路入口是 Slack、GitHub、Linear：据官方文档，请求可在 Orca Cloud 等主机取回，最长一天。事件自动化接收重复投递时按来源事件键检查已有运行，同主题事件还可能折入已有记录。排查漏报时，先区分本地时间表错过、云端请求等待和多次事件合并。[错过运行](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/dispatch/dispatch-refusal.ts#L147-L193) · [离线请求](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/index.mdx#L105-L111) · [事件合并](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/automations/automation-trigger-runs.ts#L167-L209)

**权限。** Slack、GitHub、Linear 的直接请求受 **Who can ask** 限制，通过后使用所有者的权限。事件规则另按来源和筛选条件触发。Webhook 若未设置签名密钥，持有 URL 的人就能触发。Bot 新聊天继承聊天权限或 Bot 单独设置的权限，Orca 的默认值为 **Full access**。诸如“收到邮件先起草”的指令依赖模型遵守，不能充当访问控制。[权限与触发边界](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/bots/security.mdx#L34-L81)

**课堂验证范围。** 可让 Bot 定时汇总包裹报价练习的待决事项，再让 Coordinator 按选定事项派发 Worker，分别保存运行记录、派发 ID 和集成分支测试输出。现有 [Python 与 Git 实验](../labs/README.md)只覆盖分支和报价行为。真实主机唤醒后的延时、连接器重送后的外部发帖次数仍待实测，需对齐计划时间、来源事件键、运行 ID 与外部消息记录。
