# 第四篇　工作空间

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch12"></a>

## 第 12 章　Git worktree 的隔离范围和共享状态

**读者问题**　两个 Agent 用不同 worktree 时，哪些改动仍可能影响对方？

**先修**　[第 6 章](02-getting-started.md#ch6)，能检查 Git 分支和暂存区　｜　**类型**　原理解释

### 12.1　每个 worktree 有自己的检出状态

在两个 worktree 分别检查目录、`HEAD` 和暂存区，可以定位未提交改动属于哪个工作区。

### 12.2　同一仓库共享对象和分支引用

一个 worktree 提交后，另一个 worktree 可读取新的提交对象和分支引用，同时保有自己的检出内容。

### 12.3　工作区共享路径影响文件隔离

Orca 配置的共享路径可能以符号链接实现，修改链接目标会影响使用同一目标的工作区。

**图表、练习与验收**　画目录与 Git 公共目录关系图，在练习副本验证未提交改动只出现在对应 worktree，并在另一处查询提交后的分支引用。

**资料**　[Orca worktree 模型](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/worktrees.mdx) · [Git worktree 文档](https://git-scm.com/docs/git-worktree)

**排查与实验**　[L04 子工作区为什么缺少上游改动，端口和测试数据怎么又串了？](field-guide.md#L04)

<a id="ch13"></a>

## 第 13 章　起始引用、父子工作区与分支关系

**读者问题**　为什么侧栏中的子工作区可能缺少父工作区的改动？

**先修**　[第 12 章](04-workspaces.md#ch12)，能阅读 Git 提交图　｜　**类型**　原理解释

### 13.1　起始引用确定检出的提交

创建工作区时，**Branch from** 决定从哪个引用开始，新工作区的 `HEAD` 可用于核对结果。

### 13.2　父子关系决定侧栏归属

**Parent workspace** 记录侧栏归属，分支起点仍由所选起始引用单独确定。

### 13.3　依赖上游改动时明确指定起点

新建 Worker 默认使用仓库基准分支，依赖上游分支上的提交时显式传入 `--base-branch`。

**图表、练习与验收**　对照侧栏树和 Git 提交图，创建两个同父工作区、起点不同的工作区，比较初始 `HEAD` 与上游提交是否可达。

**资料**　[分支起点与父工作区](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/worktrees.mdx) · [Worker 启动规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/orchestration-worker-specs.ts#L57)

**排查与实验**　[L04 子工作区为什么缺少上游改动，端口和测试数据怎么又串了？](field-guide.md#L04)

<a id="ch14"></a>

## 第 14 章　用 `orca.yaml` 和 `.worktreeinclude` 准备环境

**读者问题**　新建本地 Git 工作区前，环境规则和文件分别该放在哪里？

**先修**　[第 12 章](04-workspaces.md#ch12)、[第 13 章](04-workspaces.md#ch13)，认识 Git 忽略规则和 YAML　｜　**类型**　操作指南

### 14.1　让启动步骤随新检出版本生效

在新工作区检出的 `orca.yaml` 中配置 `scripts.setup`，并核对仓库设置的运行策略与命令审批。

### 14.2　从主检出目录复制忽略文件

把需要独立副本的已忽略文件列入主检出目录的 `.worktreeinclude`，在新工作区检查复制结果。

### 14.3　按路径选择共享方式

在主检出目录的 `orca.yaml` 配置 `worktree.sharedDirectories`，逐项核对路径采用写时复制还是符号链接。

**图表、练习与验收**　用配置来源表核对两边文件，创建工作区后检查 setup 的输出文件，并修改一份无敏感内容的复制文件验证副本独立。

**资料**　[Orca 仓库配置参考](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/orca-yaml.mdx)

**排查与实验**　[L04 子工作区为什么缺少上游改动，端口和测试数据怎么又串了？](field-guide.md#L04)

<a id="ch15"></a>

## 第 15 章　端口、缓存、测试数据库和工作区回收

**读者问题**　如何让两个并行测试互不干扰，并只清除指定工作区的资源？

**先修**　[第 12 章](04-workspaces.md#ch12)、[第 14 章](04-workspaces.md#ch14)，会检查监听端口和进程　｜　**类型**　操作指南

### 15.1　分配监听端口

在同一台主机为两个工作区配置不同的服务端口，用响应中的工作区标记确认访问目标。

### 15.2　分开可写缓存和数据库

给每个工作区分配独立的可写缓存路径与测试数据库，避免测试初始化或清理影响另一边的数据。

### 15.3　确认清理对象再回收

用 `orca workspace cleanup preview` 核对命中理由，核对分支和未提交文件，按归属停掉进程、回收测试资源。涉及已取消的 Worker 时，按[第 26 章](06-governance.md#ch26)核对丢弃条件。

**图表、练习与验收**　填写端口、缓存、数据库与分支清单，在练习副本回收一侧，再验证另一侧的测试数据与服务仍可访问。

**资料**　[工作区共享路径、清理和保留分支](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/worktrees.mdx)

**排查与实验**　[L04 子工作区为什么缺少上游改动，端口和测试数据怎么又串了？](field-guide.md#L04)
