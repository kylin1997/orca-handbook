# 第一篇　认知

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch1"></a>

## 第 1 章　为什么需要多个 Coding Agent（样章）

**读者问题**　同一个需求拆给多个 Agent，哪些等待能减少，哪些工作会增加？

**先修**　用过一个编码 Agent，能读 Git Diff　｜　**类型**　原理解释

### 1.1　独立修复才有并行窗口

包裹报价的运费边界和金额格式各有独立的文件与测试，可以从同一提交分别修复。

### 1.2　集成仍需共同验收

两条分支各自跑过的测试只证明各自的改动，集成分支还需检查最终报价。

### 1.3　用相同终点比较两种做法

单 Agent 与双 Agent 使用同一基准和验收集，把任务说明、交接、合并和返工计入完成时间。

**图表、练习与验收**　画串行与并行两条流程图，在练习副本试跑两种方案，保留达到完整验收集的时间和人工介入记录。

**资料**　[Orca 工作区模型](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/worktrees.mdx) · [包裹报价练习](../labs/parcel-lab/README.md)

**排查与实验**　[L02 拆开之后等得更久，这项工作适合几个 Agent？](field-guide.md#L02)

<a id="ch2"></a>

## 第 2 章　哪些任务交给单个 Agent 更合适

**读者问题**　哪些迹象表明一次会话就能完成任务？

**先修**　[第 1 章](01-decisions.md#ch1)，能区分串行依赖与独立改动　｜　**类型**　原理解释

### 2.1　用改动范围判断拆分价值

一次只改 `pricing.py` 的运费修复已有专用检查，在同一会话里定位、修改和复测即可。

### 2.2　接口未定时保留一个决策者

如果金额单位和函数签名仍待决定，前置决策确定后才能写出互相独立的实现任务。

### 2.3　用验收条件重新评估并行

当接口稳定、文件归属明确且两项修复可独立验证时，再评估拆分能否省去等待。

**图表、练习与验收**　用判断表比较单文件修复与双缺陷修复，标出每项的文件、依赖和测试，为两种选择各写一条可核查的理由。

**资料**　[独立会话的官方示例](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/first-session.mdx) · [包裹报价练习](../labs/parcel-lab/README.md)

**排查与实验**　[L02 拆开之后等得更久，这项工作适合几个 Agent？](field-guide.md#L02)

<a id="ch3"></a>

## 第 3 章　开发者、编码 Agent、Orca 和 Git 各管什么

**读者问题**　谁改代码，谁记录结果，谁判断可以交付？

**先修**　理解工作目录、分支和提交　｜　**类型**　原理解释

### 3.1　开发者定验收，编码 Agent 提交证据

开发者定义范围与验收条件，编码 Agent 在获准的范围内修改代码并报告测试结果。

### 3.2　Orca 管理工作区和 Agent 会话

Orca 提供工作区、会话和 Diff 等操作入口，受监管的编排还记录任务派发和消息。

### 3.3　Git 保存可复查的代码历史

Git 记录分支指向和提交关系，开发者可以据此核对 Agent 报告中的具体改动。

**图表、练习与验收**　用责任表标注一次修复的需求、会话、测试输出和提交，能够分别定位每份证据并指出验收负责人。

**资料**　[工作区模型](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/worktrees.mdx) · [编排核心模型](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/cli/orchestration.mdx)

**排查与实验**　[L02 拆开之后等得更久，这项工作适合几个 Agent？](field-guide.md#L02)
