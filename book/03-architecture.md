# 第三篇　架构

**适用版本**　Orca v1.4.323，2026-12-26 核对。[总目录](index.md)

<a id="ch8"></a>

## 第 8 章　桌面应用的进程、界面与通信边界

**读者问题**　点击界面后，哪些代码在渲染进程运行，哪些交给主进程？

**先修**　知道 Electron 的主进程、渲染进程和 IPC 概念　｜　**类型**　原理解释

### 8.1　主进程创建桌面窗口

主进程用 `BrowserWindow` 创建主窗口，并设置窗口使用的 preload 脚本。

### 8.2　preload 定义界面可调用的 API

preload 用 `contextBridge.exposeInMainWorld` 向渲染进程提供 `window.api`。

### 8.3　主进程接收 Runtime 调用

主进程的 `registerRuntimeHandlers` 注册 Runtime 相关 IPC 处理器，把请求交给运行时。

**图表、练习与验收**　画 Electron 进程图，选一个 Runtime IPC 调用，标出渲染端入口、preload 暴露位置和匹配的主进程处理器。

**资料**　[主窗口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/window/createMainWindow.ts) · [preload](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/preload/index.ts) · [Runtime IPC](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/ipc/runtime.ts)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch9"></a>

## 第 9 章　CLI 请求怎样到达 Runtime

**读者问题**　怎样区分参数错误、连不上 Runtime 和 Runtime 拒绝请求？

**先修**　[第 4 章](02-getting-started.md#ch4)、[第 8 章](03-architecture.md#ch8)，理解 RPC 请求与响应　｜　**类型**　原理解释

### 9.1　命令行入口解析参数

CLI 根据命令规格解析输入，把合法参数交给对应的命令处理逻辑。

### 9.2　本地客户端找到 Runtime 端点

本地传输从运行时元数据查找 Unix 套接字或 Windows 命名管道，再向端点发出请求。

### 9.3　用响应定位失败位置

把本地参数校验、传输错误和 RPC 错误分别标到调用链上，便可选择对应的排查起点。

**图表、练习与验收**　用只读命令绘制时序图，对照应用运行、Runtime 不可达和参数无效的输出，按失败层定位检查位置。

**资料**　[CLI 入口](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/index.ts) · [本地传输](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/runtime/connection/transport.ts) · [RPC 服务端](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/main/runtime/rpc/server/runtime-rpc.ts)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch10"></a>

## 第 10 章　终端、结构化会话与 Agent 身份

**读者问题**　同一种 Agent 出现在不同界面时，如何辨认调用来自哪个会话？

**先修**　[第 5 章](02-getting-started.md#ch5)、[第 9 章](03-architecture.md#ch9)，能区分终端标签和其中的进程　｜　**类型**　技术参考

### 10.1　终端会话通过伪终端运行 CLI

终端会话承载 CLI 进程的输入与输出，部分 Chat UI 会话也由终端支持。

### 10.2　结构化会话由 Agent 集成提供

支持结构化聊天的 Agent 在符合条件的本机或配对服务器会话中提供结构化界面，SSH 和 WSL 会话仍使用终端。

### 10.3　查看 Orca 解析出的会话身份

当 Orca 能识别命令来自受管会话时，`orca status --json` 返回 `caller.orcaSessionId`。

**图表、练习与验收**　对照终端和结构化会话表，从 Orca 内外分别取状态输出，能指出已解析的会话 ID 或 `caller` 缺失。

**资料**　[Chat 与 CLI 模式](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/agents/native-chat.mdx) · [状态命令规格](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/src/cli/specs/core.ts)

**排查与实验**　[L01 桌面已打开，为什么 CLI 或 Agent 还是连不上？](field-guide.md#L01)

<a id="ch11"></a>

## 第 11 章　退出和重启后，哪些状态还能恢复

**读者问题**　重开 Orca 后见到旧输出，怎样知道原来的进程还在运行？

**先修**　[第 10 章](03-architecture.md#ch10)，理解进程和终端滚动缓冲区　｜　**类型**　原理解释

### 11.1　重新显示布局与现场输出

Orca 重启时可以恢复工作区、分栏、焦点和已保存的终端输出。

### 11.2　守护进程存活才可重新附着

对于由后台守护进程托管的本地终端，常规退出后仍可附着到存活的进程。

### 11.3　主机重启与彻底退出

主机重启结束本地进程，**Quit Completely** 会在退出前关闭本地终端会话。

**图表、练习与验收**　按退出方式填写布局、旧输出和进程表，用测试进程的 PID 与持续输出判断是否附着到原进程。

**资料**　[官方会话恢复说明](https://github.com/stablyai/orca/blob/d0ea8932dcc60124d16507afa9c7b3b31a541d27/docs/site/content/docs/model/session-restore.mdx)

**排查与实验**　[L10 长任务遇到重启或额度限制，接手时从哪里恢复？](field-guide.md#L10)
