# Orca Handbook 协作说明

本仓库维护一套中文技术手册。研究对象是 `stablyai/orca`，示例项目在 `labs/`，两者各有自己的代码和验证范围。

## 进入项目或上下文压缩后

1. 读 [STATUS.md](STATUS.md)，确认最近完成项、下一项与尚缺的证据。运行 `git status --short --branch` 和 `git log -3 --oneline`，查看现场。
2. 读 [PROJECT.md](PROJECT.md) 和 [PLAN.md](PLAN.md)，以用户最近明确的要求决定本次工作范围。已经确认的约定直接沿用。
3. 按工作需要打开 [book/index.md](book/index.md)、[research/SOURCES.md](research/SOURCES.md)、[EDITORIAL.md](EDITORIAL.md) 和 [labs/README.md](labs/README.md)。只靠这些文件也应能继续写书。
4. 如果本次只涉及项目管理，先完成项目管理工作。正式调研和写作从核验 pstack 的可用状态开始，按编写规范调用相应技能。

## 写入与验收

- 用简体中文。技术名词以同版本的 Orca 代码、CLI 和界面为准。分别说明官方定义、实现事实、作者动机、实验观察和编者推断。
- 用户要求使用最新版并标注版本。每轮先核对最新正式发布和[版本登记](research/README.md)，受版本影响的文档在开头写明适用版本和核对日期。新结论附可定位的证据。版本变更时保留旧实测记录的适用范围。
- 实验起始代码保留故障样本，修复、分支和多 Agent 运行在独立副本中完成。避免把实验的 Git 历史、密钥和本机配置写进手册。
- 结束工作前检查变更、相对链接和相关示例，更新 [STATUS.md](STATUS.md) 的已完成事项、验证结果、遗留问题与下一步。阶段完成后同步 [PLAN.md](PLAN.md)。只在目标或范围变化时更新 [PROJECT.md](PROJECT.md)。
- 本地建仓与对外发布分别处理。远程仓库、公开部署及许可证由用户决定。
