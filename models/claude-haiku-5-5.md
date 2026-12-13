[模型指南](../README.md) / [对话与推理](../README.md#chat)

# claude-haiku-5-5：多轮客服对话

Claude Haiku 5.5 在目录中用于对话与文本处理，可先测试多轮上下文中的偏好保留。

[在 ModbAPI 核对 claude-haiku-5-5 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-haiku-5-5&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-haiku-5-5?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-haiku-5-5&utm_term=markdown)

## 怎么试用？

先告知只接受周末送货，再连续变更地址，核查最终确认是否仍包含周末要求。

## API 接入信息

模型 ID：`claude-haiku-5-5`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |
| 输入 | 文本、图片 |
| 输出 | 文本 |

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
  "model": "claude-haiku-5-5",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：先告知只接受周末送货，再连续变更地址，核查最终确认是否仍包含周末要求。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[给知识库设计一道必须说“不知道”的问题](../tutorials/rag-no-answer.md) · [首字慢还是生成慢？用四个时间点拆开测](../tutorials/latency-clock.md)

**相关条目**：[claude-haiku-4-5](claude-haiku-4-5.md) · [claude-haiku-4-5-20251001](claude-haiku-4-5-20251001.md) · [claude-fable-5](claude-fable-5.md)


## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
