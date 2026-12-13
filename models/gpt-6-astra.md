[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# gpt-6-astra：多步骤项目交付

GPT 6 Astra 可围绕同一需求展开设计、实现和验证，适合需要持续维护上下文的工程任务。

[在 ModbAPI 核对 gpt-6-astra 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

根据需求写一个 CSV 导入器，再用含引号与换行的数据验证，检查失败时是否留下部分数据。

## API 接入信息

模型 ID：`gpt-6-astra`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |
| 输入 | 文本、图片 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`

**相关条目**：[gpt-6.2-astra](gpt-6.2-astra.md) · [gpt-6.3-astra](gpt-6.3-astra.md) · [gpt-5.3-codex-spark](gpt-5.3-codex-spark.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://developers.openai.com/api/docs/pricing)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
