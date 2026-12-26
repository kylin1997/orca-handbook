# Orca 编排机制：任务就绪后谁派工

**适用版本**　Orca v1.4.323，提交 `d0ea8932dcc6`，2026-12-26 核对。[版本与验证范围](README.md)

把运费修复 A 和金额格式修复 B 设为验收任务 C 的前置依赖。A、B 都完成后，仍有两个决定要做。谁把两份改动放在同一个分支？谁在这个分支上启动 C？

## 调度决策归协调者

Run 保存一组任务及协调者的收件箱。协调者根据依赖和执行证据决定并发数、工作位置与下一项任务。Runtime 校验请求、记录派发、管理消息和状态。引入这一模型的 PR 把自动放置、自动重试和代码集成跟踪列在设计边界之外。这里有作者的直接说明。[PR #9925](https://github.com/stablyai/orca/pull/9925) · [合入提交](https://github.com/stablyai/orca/commit/cd05f2ff93b52c4b9b4b39e1c65d1a16bb93da99)

因此，C 的 `--deps` 可以表达先后关系。要让 C 检查正确版本，协调者还需收集两个提交，完成集成，把集成工作区交给 C。若 A 的任务只要求“检查并报告”，A 可以成功完成检查并在报告中列出失败项。此时依赖可能已满足，是否继续发布仍要读报告。[任务说明约定](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration.md#L187-L193)

## 先分清四个标识

| 标识 | 需要它的场景 | 容易犯的错 |
| --- | --- | --- |
| Run ID | 查目标和协调者，区分同时存在的多组工作 | 用会改变绑定的 `run-use` 做只读查询。查看用 `run-show` |
| Task ID | 追踪要交付的工作项 | 失败重试用 `--spec` 另建任务，丢掉原任务的关联 |
| Dispatch ID | 读取、停止、报告某一次尝试 | 复用终端后仍拿上一个任务的 ID 汇报 |
| Request ID | 追查某次写请求的结果 | 网络超时后直接申请新尝试，原请求可能已经生效 |

查到 `request-show` 返回 `completed` 说明对应写请求已经落地。应按回执使用同一个 `--retry-request` 取回结果。`absent` 也不能证明没有执行过，回执可能已被清理。只有已确认尝试失败且原因已修正，才考虑以原 Task 和最新失败 Dispatch 做 `--retry-of`。[命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts) · [恢复规则](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md)

## 提问、决策门与完成报告

Worker 需要业务判断时使用 `ask`。运行时将问题关联到 Dispatch，协调者用消息 ID 执行 `reply`。当前实现支持先返回 pending，由后续通知带回答案。需要审计历史时用 `inbox`。旁观脚本使用 `check --peek`，默认 `check` 会消费一批消息。[提问](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/messaging/ask-methods.ts) · [回复](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/methods/orchestration/messaging/reply-method.ts) · [读取语义](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration.ts#L70)

决策门适合把“是否允许做下一步”记录在任务上。两个门都待处理时只答一个，任务仍受阻。最后一个门已有答案但上游尚未完成时，任务仍需等待。门记录的是回答，编排策略要解释回答的业务含义，例如回答“拒绝发布”后禁止派发上线任务。重复写相同答案可重放，写入相反答案会得到 `answer_conflict`。[决策门用例](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/decision-gates/decision-gate-resolution.test.ts#L14-L64)

完成报告由实际执行者发出。Runtime 对照发送者、Task 和 Dispatch 并结算。授权之外的报告即使先到，也不能提前释放依赖任务。提交过程中发生回滚时，要保住外层事务。这两条行为都有专项回归用例。[身份竞态](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/workers/lifecycle/lifecycle-reconciliation.test.ts#L166) · [事务回滚](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/messages/message-batch-atomicity.test.ts#L85)

## 三次修复揭示的故障

| 上游记录 | 曾经的实际问题 | 课程中的验证动作 |
| --- | --- | --- |
| [#42535](https://github.com/stablyai/orca/pull/42535) | 报告文件读空，任务仍有可能被结算 | 提交前检查正文，至少写明产物、结果和缺口 |
| [#49221](https://github.com/stablyai/orca/pull/49221) | 同一终端先后接单，用旧 Dispatch 汇报时，当前任务持续悬挂 | 重用会话后先核对新任务的两项 ID，遇到 `dispatch_inactive` 查当前尝试 |
| [#81407](https://github.com/stablyai/orca/pull/81407) | 短时间重发同名启动，新目录自动加序号 | 查看 warning 与已有尝试。工作区名无法承担请求去重 |

## 进程消失后的恢复顺序

1. 收到没有 `worker_done` 的退出报告后，读取 `worker-show`、最近输出和工作区改动。`exited` 表示退出已确认。`lost` 或 `unverifiable` 时原进程可能仍在写入。
2. 查明原请求和本次尝试的结果，确认没有两个执行者持有同一工作区。用户主动取消的任务保持取消。
3. 对尚未熔断、已失败且原因已修复的尝试，使用原任务与 `--retry-of`。同一重试链连续三次启动失败会触发熔断，Worker 主动报告任务失败不计入这三次启动失败。熔断后停止重试，按[第 25 章](../book/06-governance.md#ch25)核实用户意图和旧尝试状态。
4. 区分终止进程、释放已结算会话和删除工作区。`worker-abandon` 隔离派发权，进程仍可能继续执行。丢弃草稿前按[第 26 章](../book/06-governance.md#ch26)逐项核实授权、退出证据和工作区归属。

依据[退出观察](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/workers/lifecycle/worker-exit-observation.ts#L43)与[恢复指南](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md#L34)。现场网络故障、跨主机重试和真实账号权限提示仍需实机验证。
