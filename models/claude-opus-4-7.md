[模型指南](../README.md) / [对话与推理](../README.md#chat)

# claude-opus-4-7：架构决策记录

Claude Opus 4.7 侧重复杂推理，可把设计讨论整理成有依据的技术决策记录。

[在 ModbAPI 核对 claude-opus-4-7 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-7&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-opus-4-7?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-7&utm_term=markdown)

## 怎么试用？

根据评审纪要列出被否决的缓存方案和理由，标明缺乏证据的观点，检查是否虚构与会者结论。

## API 接入信息

模型 ID：`claude-opus-4-7`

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
  "model": "claude-opus-4-7",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：根据评审纪要列出被否决的缓存方案和理由，标明缺乏证据的观点，检查是否虚构与会者结论。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[逐条比较两版活动规则，找出真正的改动](../tutorials/policy-diff.md) · [模型升级前怎样定位被平均分掩盖的退步？](../tutorials/eval-drift.md)

**相关条目**：[claude-opus-4-5-20251101](claude-opus-4-5-20251101.md) · [claude-opus-4-6](claude-opus-4-6.md) · [claude-opus-4-5](claude-opus-4-5.md)


## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
