# Orca v1.4.323 验证记录

2026-12-26，Linux，Node.js 24.22.3，npm 11.19.1，Vitest 5.1.2。源码提交 `d0ea8932dcc60124d16507afa9c7b3b31a541d27`。[完整版本表](README.md)

## 编排相关测试

在独立源码副本中执行了 4 个上游测试文件，**26 项全部通过，退出码 0**。这些用例覆盖本地数据库和模拟终端事件。它们不能证明真实模型、桌面权限提示或跨主机网络的行为。

| 测试文件 | 检查的行为 |
| --- | --- |
| [decision-gate-resolution](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/decision-gates/decision-gate-resolution.test.ts) | 首次回答、重放、冲突、依赖未完成、多个门以及重试限制 |
| [lifecycle-reconciliation](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/workers/lifecycle/lifecycle-reconciliation.test.ts) | 完成报告与外层事务、派发身份、外来报告先到、重复结果 |
| [message-batch-atomicity](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/messages/message-batch-atomicity.test.ts) | 完成消息写入回滚后，外层事务仍然有效 |
| [external-worker-terminal-exit](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/workers/lifecycle/external-worker-terminal-exit.test.ts) | 只释放能确认退出的对应进程，保留睡眠、重启、失联等现场 |

## 如何复跑

使用独立的研究目录，下载并解包 [v1.4.323 源码](https://github.com/stablyai/orca/archive/refs/tags/v1.4.323.tar.gz)。把[本次 Vitest 配置](handbook.config.mjs)放在 `orca-1.4.323/` 的同级目录，进入这个父目录后执行以下 Bash 命令。依赖仅用于本轮专项测试。

```bash
npm install --prefix . --ignore-scripts --no-audit --no-fund --fetch-retries=0 --no-save \
  vitest@5.1.2 zod@4.6.7 @electron-toolkit/tsconfig@2.0.0 @noble/hashes@1.8.2 ws@8.23.2 semver@7.8.6 \
  stream-chain@4.4.2 stream-json@3.9.0 smol-toml@1.9.1 jsonc-parser@3.3.1 yaml@2.9.1 tweetnacl@1.0.3 \
  @xterm/headless@6.1.0-beta.338 @xterm/addon-serialize@0.15.0-beta.334 @xterm/addon-unicode11@0.10.0-beta.334
cd orca-1.4.323
../node_modules/.bin/vitest run \
  src/main/runtime/orchestration/db/decision-gates/decision-gate-resolution.test.ts \
  src/main/runtime/orchestration/workers/lifecycle/lifecycle-reconciliation.test.ts \
  src/main/runtime/orchestration/db/messages/message-batch-atomicity.test.ts \
  src/main/runtime/orchestration/workers/lifecycle/external-worker-terminal-exit.test.ts \
  --config ../handbook.config.mjs
```

配置从上游 `src/packages/process-host/package.json` 的 `orca-source` 导出解析工作区包，并使用上游 [Vitest 预加载脚本](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/config/scripts/test-runtime/environment/vitest-headless-emulator-preload.ts)。首次简化运行曾有 6 项因模拟器未加载而失败。补齐预加载后复跑相同 4 个文件，使用单个测试进程，未修改业务源码或测试断言。

```text
Test Files  4 passed (4)
     Tests  26 passed (26)
  Duration  99.37s
```

## 交付练习

本地副本用 Git worktree 验证拆分与集成，两个独立反例经复跑确认。起始样本、分支验收和 CLI 对照结果见[交付实验](04-delivery.md)。该实验使用 Python 3.12.14 和 Git 2.56.1。手册仓库保留原始缺陷。

## 后续实测

在同版桌面环境中记录 `orca status --json` 与 `orca skills get orchestration --full`，Linux 用 `orca-ide`。核对设置面板和可用权限模式。再让实际 Worker 完成派工、提问、交付和异常恢复，记录脱敏回执和最终工作区。当前环境没有安装 Orca 桌面端，尚未用真实模型执行这些步骤。

## Bots 专项验证

2026-12-26，Orca v1.4.323。沿用上面的研究目录、依赖和配置，在源码根目录执行。

```bash
../node_modules/.bin/vitest run \
  src/main/automations/dispatch/bot-automation-precheck-env.test.ts \
  src/main/bots/automations/bot-pr-watch-policy.test.ts \
  src/main/automations/automation-scheduled-run-spread.test.ts \
  --config ../handbook.config.mjs --isolate
```

**以上 3 个文件共 8 项通过。** 分别检查预检所用的聊天身份、PR 监控对草稿与重复事件的处理，以及调度错峰和部分等待任务的重启恢复。测试范围限于这些用例。

另试跑两项，均未计入通过数。

- `src/main/automations/dispatch/precheck-runner.test.ts` 检查 POSIX 后台子进程忽略终止信号时的清理。默认超时后把用例时限调到 30 秒仍超时。尚不能判定原因，不能据此保证预检超时后所有子进程都已退出。
- `src/main/bots/team-share/worker-starter-refusal.test.ts` 起初缺少 esbuild。另装 0.28.2 并在临时配置中指定路径后，测试夹具构建仍缺少 micromark-extension-gfm、rehype-raw 等依赖，用例未执行。团队共享时的启动拒绝行为仍需在完整开发环境核验。

[Bot 实验](../labs/bots.md)的 Git 时间窗和报价判据已在临时副本验证。基准时间窗 1 条提交，前一天 0 条。只修正运费边界时，A 组 7 项通过，完整集 13 项中 5 项失败，10000 分输出 `shipping=0.0 total=100.0`。没有接入模型、桌面定时器或外部连接器。
