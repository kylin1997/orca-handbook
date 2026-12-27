# 第八篇　扩展

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch37"></a>

## 第 37 章　用 CLI、Skills 和 MCP 连接已有开发流程

**读者问题**　怎样让新会话在指定主机上查到项目已有的工具？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 9 章](03-architecture.md#ch9)、[第 27 章](06-governance.md#ch27)　｜　**类型**　操作指南

### 37.1　找到本次会话的 CLI

按内置技能解析当前会话的可执行文件，尤其要区分普通 Linux 终端里的 Orca CLI 和同名读屏程序。

### 37.2　读取当前版本的技能说明

用选定的 CLI 执行 `skills get orca-cli`，根据返回的指南找出列举工作区的命令。

### 37.3　核实 MCP 工具在哪台机器生效

在目标主机查看 `mcp list --json`，再用新会话调用现有工具的一项只读操作，比较配置清单和实际可见工具。

**图表、练习与验收**　填写“主机、CLI、技能、工具结果”对照表。保留一次查询的主机名和返回值，读者可据此核对操作落在哪台机器上。

**资料**　[CLI 技能入口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/skills/orca-cli/SKILL.md) · [MCP 主机配置](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/agents/mcp-servers.mdx)

**排查与实验**　[L13 手动运行正常，为什么接入远程主机或 Bot 后失败？](field-guide.md#L13)

<a id="ch38"></a>

## 第 38 章　在本机、SSH 目标和远程 Orca Server 之间选择

**读者问题**　仓库放在另一台机器上时，哪台机器负责运行 Agent、保存账号和维持会话？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 8 章](03-architecture.md#ch8)、[第 12 章](04-workspaces.md#ch12)　｜　**类型**　原理解释

### 38.1　在本机建立对照

在工作区终端记录主机名、仓库路径和当前提交，作为切换到远端后辨认运行位置的依据。

### 38.2　通过 SSH 使用远端工作区

沿 SSH 连接标出桌面端和远端工作区，查明项目工具链在哪里安装、测试命令在哪里执行。

### 38.3　连接另一台 Orca Server

远程服务器保存工作区、终端和 Agent 会话，客户端展示界面，模型账号需要在服务器上配置。

**图表、练习与验收**　绘制三种部署的主机图。在可用的远端工作区重复本机检查，实际主机名、仓库路径与图中位置应一致。

**资料**　[SSH 工作区](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/ssh.mdx) · [远程服务器](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/remote-servers.mdx)

**排查与实验**　[L13 手动运行正常，为什么接入远程主机或 Bot 后失败？](field-guide.md#L13)

<a id="ch39"></a>

## 第 39 章　沿一个小改动了解 Orca 本地开发、测试和贡献流程

**读者问题**　改一行 Worker 启动提示，怎样让维护者复查用户看到的差异？

**先修**　[第 7 章](02-getting-started.md#ch7)、[第 19 章](05-orchestration.md#ch19)、[第 37 章](08-extensions.md#ch37)　｜　**类型**　教程

### 39.1　在开发工作区运行 Orca

对照贡献指南核实 Node、pnpm、Bun 和原生编译工具，在独立 worktree 启动开发实例。

### 39.2　沿调用位置修改提示

从同名 Worker 的提示函数找到启动调用方，用同一个输入记录修改前后的提示，保留原有派发标识。

### 39.3　准备评审所需的证据

在候选提交上运行 `pnpm check:changed`，按外部贡献者规则在本地 PR 草稿中写明对应 Issue 和复现步骤。

**图表、练习与验收**　用对照表并排放入旧提示、新提示和触发条件。让同伴从草稿复现一次提示，核对派发标识和工作区，再查检查命令的退出码。

**资料**　[贡献指南](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/.github/CONTRIBUTING.md) · [启动提示实现](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/orchestration/db/worker-dispatch/same-name-worker-start.ts)

**排查与实验**　[L13 手动运行正常，为什么接入远程主机或 Bot 后失败？](field-guide.md#L13)
