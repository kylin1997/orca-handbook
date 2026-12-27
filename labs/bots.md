# Bot 实验　从一份日报追到一次派发

**适用版本**　Orca v1.4.323，2026-12-26 核对。[第七篇](../book/07-bots.md) · [实验室](README.md) · [验证范围](../research/VERIFICATION.md)

以下是桌面演练设计。需要已登录的 Agent，运行会消耗该账号的额度。用本机专用练习仓库，全程只在 Orca 聊天中回复。不要接入生产仓库、外部发帖渠道或真实订单。

## A　给日报准备一个可以核对的答案

按[练习说明](parcel-lab/README.md)在手册仓库外初始化副本。进入副本，在 Bash 记录下面的输出。时间取自提交者时间，前后各留一分钟。

```bash
git rev-parse --show-toplevel
git rev-parse HEAD
t=$(git show -s --format=%ct HEAD)
printf 'UTC epoch seconds: %s to %s\n' "$((t-60))" "$((t+60))"
git log main --since="@$((t-60))" --until="@$((t+60))" --oneline
git --no-optional-locks status --short
```

按[第 30 章](../book/07-bots.md#ch30)创建 Bot。使用支持审批的 Codex，先确认当前聊天是 **Ask for approval**。将下面三处占位符替换成上面的输出。

> 仅读取《仓库绝对路径》的 main 分支。列出提交者时间在 Unix 秒《起点》到《终点》之间的提交短号和标题，另报仓库根目录和当前 HEAD。没有提交就明确写零条。只回复本聊天，不改文件、不推送、不外发。若需 Worker，先告诉我将读取的仓库与分支。

在只有一次提交的副本中应找到一条记录。把时间窗整体提前一天再查，应为零条。检查实际执行位置、提交号与前后工作区状态，若查询用的是另一个检出目录，应先核实两个目录指向的仓库和提交。只看干净的 Git 状态无法证明没有外部操作。

## B　手动成功，定时却跳过

1. 请 Bot 为上述查询建立一条只回聊天的定时规则。指定本机、时区和下一个便于观察的时刻，在规则中设置预检命令 `exit 1`。确认面板中只有一条已启用的练习规则。
2. 点一次 **Run now**，保存运行 ID。保持主机唤醒并等到下一次定时调度，分别核对手动和定时记录。手动请求绕过预检，定时记录应为 `skipped_precheck`。若完全没有记录，先核对主机、开关与时间。
3. 将同一条规则的预检改为 `exit 0`，等下一次定时运行。通过预检只说明允许继续，仍要核对实际回复。结束后暂停规则，确认没有下一轮执行。

在规则所在主机按[第 4 章](../book/02-getting-started.md#ch4)选择 CLI。将 `<automationId>` 替换成规则 ID，执行 `orca automations runs --id <automationId> --json`。保存每次的计划时间、触发方式、状态和脱敏错误。原理见[定时预检](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/automations.mdx#L46)。

## C　Bot 回复了，代码交付了吗

日报 Bot 继续保持只读。另建仅本人使用的练习 Bot，允许它在审批后派发修改任务。请这个 Bot 在独立工作区派发一次运费修复，只改 `pricing.py`。要求另一位 Worker 在修复提交上只读验收，运行[练习中的 A 组及完整测试](parcel-lab/README.md)，并检查输入 10000 分的实际报价。不要合并、推送或部署。

| 证据 | 怎么判定 |
| --- | --- |
| 事项编号、修复与复核的派发 ID | 能分别追到两次尝试 |
| 修复提交与复核工作区 HEAD | 两者一致才比较测试结果 |
| A 组与完整集 | A 组 7 项应通过。只修运费时仍有金额格式缺陷，完整集应失败 |
| 人工决定 | 退回补齐格式。若已提前修改其他文件，先查越界改动 |

若 Bot 只给出计划，记录未派发原因。若需要人工批准，记录阻塞点。暂停自动化后也要单独确认 Worker 是否退出，按[清理条件](../book/06-governance.md#ch26)保留或处理现场。
