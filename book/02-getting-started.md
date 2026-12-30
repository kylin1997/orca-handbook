# 第二篇　入门

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch4"></a>

## 第 4 章　安装桌面端并验证 CLI 连接

**读者问题**　如何确认终端调用的是刚装好的 Orca？

**先修**　知道本机系统和处理器架构，会打开终端　｜　**类型**　教程

### 4.1　选择安装包

下载与系统和架构匹配的 v1.4.323 安装包，启动桌面端并查看版本。

### 4.2　确认命令解析位置

在 **Settings → General → Orca CLI** 注册命令。优先使用 `ORCA_CLI_COMMAND` 指定的程序。未指定时，带 `ORCA_DEV_REPO_ROOT` 的开发会话用 `orca-dev`，Linux 外部终端用 `orca-ide`，其余用 `orca`。

### 4.3　用状态命令检查 Runtime

保持桌面端运行，用上一步选定的程序执行 `status --json`。例如 Linux 系统终端通常运行 `orca-ide status --json`，直接运行 `orca` 可能启动读屏程序。

**图表、练习与验收**　对照平台与命令表记录应用版本、CLI 路径和状态 JSON，确认状态命令成功连接 Runtime。

**资料**　[命令选择规则](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/skills/orca-cli/SKILL.md#L24-L34) · [官方安装说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/install.mdx) · [CLI 安装与验证](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/overview.mdx)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch5"></a>

## 第 5 章　接入 Claude Code 与 Codex，确认账号、运行位置和权限

**读者问题**　怎样确认两个 Agent 分别在哪台机器上、以什么账号和权限运行？

**先修**　[第 4 章](02-getting-started.md#ch4)，已有 Claude Code 与 Codex 的登录方式　｜　**类型**　教程

### 5.1　在运行主机上确认可执行程序

先在本机系统终端确认 Claude Code 和 Codex 可用，再对照 `Settings → Agents` 中的启动命令。

### 5.2　验证实际使用的账号

用各自 CLI 的登录状态确认账号。先记下预期账号，在第 6 章启动 Orca 会话后比对。

### 5.3　启动前检查权限

本版新装默认允许 Agent 跳过审批。首次启动前，在 **Settings → Agents → Agent Permissions** 选 **Manual**。另查自定义参数、环境变量和已有会话，它们可能保留原权限。

**图表、练习与验收**　逐个记录运行主机、程序路径、脱敏账号和预期权限。若仍有跳过审批的自定义参数，先处理再启动。

**资料**　[支持的 Agent 与权限默认值](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/agents/supported.mdx)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch6"></a>

## 第 6 章　从已有仓库创建工作区，启动第一个会话

**读者问题**　怎样让第一次改动发生在可单独审查的 Git 工作区里？

**先修**　[第 5 章](02-getting-started.md#ch5)，已按[包裹报价练习](../labs/parcel-lab/README.md)初始化独立仓库　｜　**类型**　教程

### 6.1　认识工作台：项目、工作区与会话三层

动手前先认清工作台的三层关系：项目登记一个仓库及其基准引用，工作区是从基准派生的独立 Git worktree，会话是工作区里运行的 Agent 终端。侧栏按这三层组织。环境准备（`orca.yaml` 与 `.worktreeinclude`）的细节见[第 14 章](04-workspaces.md#ch14)。

### 6.2　登记练习仓库

通过 **Add project** 选中练习仓库，确认项目显示的基准引用指向练习起始提交。

### 6.3　创建运费修复工作区

检查 **Branch from** 后新建工作区。依次启动两个会话，按第 5 章的表核对主机、账号和权限。用无害操作检查审批提示，若与预期不符，先停下排查。

### 6.4　在会话里交付第一个任务

只让其中一个 Agent 修 `pricing.py` 的免运费边界，并运行 `python3 -m unittest -v test_baseline check_a`。

**图表、练习与验收**　用仓库、工作区、会话关系图核对现场，保存新分支、工作目录、Diff 和指定测试的退出码。

**资料**　[官方首次会话教程](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/first-session.mdx) · [包裹报价练习](../labs/parcel-lab/README.md)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch7"></a>

## 第 7 章　阅读 Diff、批量反馈、提交和发起评审

**读者问题**　怎样从第一份 Diff 得到一笔可以复查的提交？

**先修**　[第 6 章](02-getting-started.md#ch6)，能区分暂存区与工作目录　｜　**类型**　教程

### 7.1　核对 Diff 与验收条件

逐行确认运费边界改动，检查负数仍抛出 `ValueError`。

### 7.2　批量发送行内反馈

在变更行上记录反馈，用 **Send to agent** 将批注一次发给负责修复的会话。

### 7.3　提交并准备评审

复测后暂存确认过的文件并提交，有获准推送的远程仓库时再检查源分支与目标分支并创建 PR。

### 7.4　把一次改动收进日常工作流

入门阶段的工作流是一圈：登记项目 → 建工作区 → 启动会话交付任务 → 读 Diff 与反馈 → 复测提交 → 发起评审。多任务并行时，这一圈扩展为写规格、派工、收集报告与集成验收，见[第五篇](05-orchestration.md#ch16)与[交付路线](index.md#delivery)。

**图表、练习与验收**　沿评审流程提交本地练习，用 `git show HEAD` 核对提交内容，另附该提交上的测试命令与结果，并从提交内容拟出评审说明。

**资料**　[批量发送 Diff 批注](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/review/annotate-ai-diff.mdx) · [提交、推送和 PR](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/review/commit-push.mdx)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)
