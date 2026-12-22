[模型指南](../README.md) / [对话与推理](../README.md#chat)

# gpt-5.6-terra：长列表去重

目录列出 Terra 对话标识。用保序去重和空值处理验证迁移脚本，比只观察回答长短更容易定位差异。

[在 ModbAPI 核对 gpt-5.6-terra 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.6-terra&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/gpt-5-6-terra?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.6-terra&utm_term=markdown)

## 怎么试用？

将 A01、a01、A1、空值、B02 按忽略大小写去重，保留首次拼写，不删除前导零。

## API 接入信息

模型 ID：`gpt-5.6-terra`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-23 公开目录列出：openai、openai-response

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "gpt-5.6-terra",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：将 A01、a01、A1、空值、B02 按忽略大小写去重，保留首次拼写，不删除前导零。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $2、输出 $12 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $100。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[用户切换会话后，怎样隔离迟到的文本片段？](../tutorials/stream-cancel.md)

**相关条目**：[gpt-5.6-sol](gpt-5.6-sol.md) · [gpt-6-sol](gpt-6-sol.md) · [gpt-6.1-sol](gpt-6.1-sol.md)


## 配套工具

- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-23

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
