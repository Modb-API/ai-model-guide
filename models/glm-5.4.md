[模型指南](../README.md) / [对话与推理](../README.md#chat)

# glm-5.4：中文工单分流

目录提供兼容对话路由。中文工单可先检查多意图与否定表达，再决定是否接入自动分派。

[在 ModbAPI 核对 glm-5.4 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.4&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/glm-5-4?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.4&utm_term=markdown)

## 怎么试用？

把“不要退款，请补发漏寄的配件，顺便更正地址”分成两个待办，禁止创建退款单。

## API 接入信息

模型 ID：`glm-5.4`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-19 公开目录列出：openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "glm-5.4",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：把“不要退款，请补发漏寄的配件，顺便更正地址”分成两个待办，禁止创建退款单。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $1.4、输出 $4.4 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $50.0。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[一条评论里有褒有贬，怎样按方面打标签？](../tutorials/review-aspects.md) · [给知识库设计一道必须说“不知道”的问题](../tutorials/rag-no-answer.md) · [输出被截断时怎样保留草稿并恢复列表？](../tutorials/api-stop.md) · [模型返回代码围栏时，怎样安全提取 JSON 正文？](../tutorials/json-envelope.md) · [盲评怎样发现评审偏爱第一个答案？](../tutorials/blind-position.md) · [同一问题连续运行三次，怎样统计稳定性？](../tutorials/eval-repeat.md)

**相关条目**：[glm-5.3](glm-5.3.md) · [claude-haiku-4-5](claude-haiku-4-5.md) · [claude-haiku-4-5-20251001](claude-haiku-4-5-20251001.md)


## 配套工具

- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-19

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
