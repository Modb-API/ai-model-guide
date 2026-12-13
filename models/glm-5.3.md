[模型指南](../README.md) / [对话与推理](../README.md#chat)

# glm-5.3：控制推理篇幅

GLM 5.3 的目录说明提到思考长度控制。可用约束较多、答案明确的问题比较不同设置。

[在 ModbAPI 核对 glm-5.3 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.3&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/glm-5-3?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.3&utm_term=markdown)

## 怎么试用？

给三位同事安排两个值班时段，附上不可用时间。对比不同设置下的约束满足率和耗时。

## API 接入信息

模型 ID：`glm-5.3`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

快照未注明路径，请先确认接入协议。

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "glm-5.3",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：给三位同事安排两个值班时段，附上不可用时间。对比不同设置下的约束满足率和耗时。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $8、输出 $28 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $300。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[GLM 5.2 和 5.3：结构化输出如何评分？](../tutorials/glm-json.md) · [订单变更抽取：空值、清除和零怎样区分？](../tutorials/order-patch.md) · [库存汇总前怎样统一箱、包和件？](../tutorials/stock-units.md) · [怎样用三条查询判断重排是否有用？](../tutorials/retrieval-rank.md) · [SSE 的多行 data 和心跳应该怎样显示？](../tutorials/sse-multiline.md) · [并发批处理乱序返回，怎样对齐原始行？](../tutorials/batch-order.md) · [工单分类准确率很高，为什么仍漏掉大半急件？](../tutorials/eval-confusion.md)

**相关条目**：[glm-5.4](glm-5.4.md) · [claude-fable-5](claude-fable-5.md) · [claude-fable-5-1](claude-fable-5-1.md)


## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
