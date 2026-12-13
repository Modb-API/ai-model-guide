[模型指南](../README.md) / [对话与推理](../README.md#chat)

# gemini-3.8-flash-tiered：混合难度请求

Gemini 3.8 Flash Tiered 是分级推理标识，适合在简单问答和复杂问题混合的队列中测试。

[在 ModbAPI 核对 gemini-3.8-flash-tiered 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

交替提交摘要与排班问题，按题型分别统计耗时和正确率，避免平均值掩盖慢请求。

## API 接入信息

模型 ID：`gemini-3.8-flash-tiered`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 文本 |

接口路径：

- `/v1beta/models/gemini-3.8-flash-tiered:generateContent`

**相关条目**：[gemini-3.8-flash](gemini-3.8-flash.md) · [gemini-3.8-flash-high](gemini-3.8-flash-high.md) · [gemini-3.8-flash-low](gemini-3.8-flash-low.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
