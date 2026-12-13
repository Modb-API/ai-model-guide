[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# codex-auto-review：变更审查

Codex Auto Review 是代码审查用途的标识。适合围绕已有变更检查行为回归，输出可复现的问题。

[在 ModbAPI 核对 codex-auto-review 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

审查一段把小于改成小于等于的差异，只报告会改变行为的输入，要求给出最小测试样例。

## API 接入信息

模型 ID：`codex-auto-review`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

快照未注明路径，请先确认接入协议。

**相关条目**：[gpt-5.3-codex-spark](gpt-5.3-codex-spark.md) · [claude-opus-4-8](claude-opus-4-8.md) · [claude-opus-5-5](claude-opus-5-5.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
