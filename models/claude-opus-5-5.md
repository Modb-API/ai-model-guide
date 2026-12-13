[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# claude-opus-5-5：大型工程重构

Claude Opus 5.5 可用于长流程编程和系统级修改，适合分析跨包依赖与迁移风险。

[在 ModbAPI 核对 claude-opus-5-5 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

拆分共用模块并列出旧入口的兼容计划，核查是否引入循环依赖和重复实现。

## API 接入信息

模型 ID：`claude-opus-5-5`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |
| 输入 | 文本、图片 |
| 输出 | 文本 |

接口路径：

- `/v1/messages`

**相关条目**：[claude-opus-4-8](claude-opus-4-8.md) · [claude-sonnet-4-5-20250929](claude-sonnet-4-5-20250929.md) · [claude-sonnet-5](claude-sonnet-5.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://platform.claude.com/docs/en/about-claude/pricing)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
