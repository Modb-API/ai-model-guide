[模型指南](../README.md) / [对话与推理](../README.md#chat)

# claude-fable-5-2：多版本条款比对

可用 Messages 或 Chat Completions 接入。迁移 Fable 路由时，可先用同一份带修订记录的文本对照两版结果。

[在 ModbAPI 核对 claude-fable-5-2 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-fable-5-2&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-fable-5-2?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-fable-5-2&utm_term=markdown)

## 怎么试用？

旧约定为周三前提交，新约定改为周五，附件仍写周三。请列出冲突并标注出处，不自行认定有效日期。

## API 接入信息

模型 ID：`claude-fable-5-2`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/messages`
- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-19 公开目录列出：anthropic、openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "claude-fable-5-2",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：旧约定为周三前提交，新约定改为周五，附件仍写周三。请列出冲突并标注出处，不自行认定有效日期。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $8、输出 $40 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $360。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[把一份周报改成两种长度，保留统计口径](../tutorials/brief-limits.md)

**相关条目**：[claude-fable-5](claude-fable-5.md) · [claude-fable-5-1](claude-fable-5-1.md) · [claude-haiku-4-5](claude-haiku-4-5.md)


## 配套工具

- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-19

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
