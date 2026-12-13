[模型指南](../README.md) / [对话与推理](../README.md#chat)

# grok-4.5：观点梳理

Grok 4.5 可用于对话和分析，适合从讨论中区分事实、观点与待验证假设。

[在 ModbAPI 核对 grok-4.5 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.5&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/grok-4-5?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.5&utm_term=markdown)

## 怎么试用？

将项目群的讨论按三类整理，每项附原句，检查是否把预测误写成已发生事件。

## API 接入信息

模型 ID：`grok-4.5`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |
| 输入 | 文本 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "grok-4.5",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：将项目群的讨论按三类整理，每项附原句，检查是否把预测误写成已发生事件。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[门店名单去重：怎样避免把同名分店合并？](../tutorials/entity-dedup.md)

**相关条目**：[grok-4.6](grok-4.6.md) · [grok-4.7](grok-4.7.md) · [claude-haiku-4-5](claude-haiku-4-5.md)


## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
