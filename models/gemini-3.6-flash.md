[模型指南](../README.md) / [对话与推理](../README.md#chat)

# gemini-3.6-flash：批量摘要与归档

Gemini 3.6 Flash 适合将不同长度的材料归为统一格式，便于后续检索。

[在 ModbAPI 核对 gemini-3.6-flash 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.6-flash&utm_term=markdown) · 历史记录

## 怎么试用？

给每篇公告生成标题、日期和一句摘要，核对正文日期与发布日期有没有混用。

## API 接入信息

模型 ID：`gemini-3.6-flash`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 文本 |

接口路径：

- `/v1beta/models/gemini-3.6-flash:generateContent`

## 如何接入和核算费用？

2026-12-23 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：gemini-3.6-flash。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[一条评论里有褒有贬，怎样按方面打标签？](../tutorials/review-aspects.md) · [SSE 的多行 data 和心跳应该怎样显示？](../tutorials/sse-multiline.md)

**相关条目**：[gemini-3.8-flash](gemini-3.8-flash.md) · [gemini-3.8-flash-tiered](gemini-3.8-flash-tiered.md) · [gemini-4-carbon](gemini-4-carbon.md)


## 配套工具

- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-23

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
