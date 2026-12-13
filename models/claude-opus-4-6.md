[模型指南](../README.md) / [对话与推理](../README.md#chat)

# claude-opus-4-6：长文档核对

Claude Opus 4.6 可用于对照跨章节的定义、例外条款和执行细则。

[在 ModbAPI 核对 claude-opus-4-6 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-6&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-opus-4-6?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-6&utm_term=markdown)

## 怎么试用？

列出同一服务周期在正文与附录中的冲突，逐条给章节号和原句，检查是否混淆工作日与自然日。

## API 接入信息

模型 ID：`claude-opus-4-6`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/messages`

## 如何接入和核算费用？

2026-12-13 公开目录列出：anthropic、openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "claude-opus-4-6",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：列出同一服务周期在正文与附录中的冲突，逐条给章节号和原句，检查是否混淆工作日与自然日。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[Claude Sonnet 和 Opus：发布说明怎么验收？](../tutorials/claude-reviews.md) · [多文档问答：怎样把班次和站台准确关联？](../tutorials/rag-merge.md) · [模型升级前怎样定位被平均分掩盖的退步？](../tutorials/eval-drift.md)

**相关条目**：[claude-opus-4-5-20251101](claude-opus-4-5-20251101.md) · [claude-opus-4-7](claude-opus-4-7.md) · [claude-opus-4-5](claude-opus-4-5.md)


## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [Claude 工具调用示例](https://modb-api.github.io/claude-api-examples/)：逐步查看 Messages 请求、工具选择和结果回传，检查工具调用 ID 如何对应。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
