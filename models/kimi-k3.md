[模型指南](../README.md) / [对话与推理](../README.md#chat)

# kimi-k3：跨文档研究

Kimi K3 适合将多份长材料合并成一份带来源的研究提纲。

[在 ModbAPI 核对 kimi-k3 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/kimi-k3?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3&utm_term=markdown)

## 怎么试用？

按年份合并三份项目复盘，给每个结论标出原文小节，抽查是否把后来的结论写进早期记录。

## API 接入信息

模型 ID：`kimi-k3`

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
  "model": "kimi-k3",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：按年份合并三份项目复盘，给每个结论标出原文小节，抽查是否把后来的结论写进早期记录。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

[会议纪要怎样提取负责人和截止时间？](../tutorials/meeting-actions.md) · [RAG 分块把条件切断了，怎样找回例外条款？](../tutorials/rag-boundary.md) · [多文档问答：怎样把班次和站台准确关联？](../tutorials/rag-merge.md) · [长资料超过输入预算，如何保留关键证据？](../tutorials/context-trim.md) · [用户切换会话后，怎样隔离迟到的文本片段？](../tutorials/stream-cancel.md) · [双人访谈转写怎样检查说话人归属？](../tutorials/audio-speakers.md)

**相关条目**：[kimi-k3.1-pro-highspeed](kimi-k3.1-pro-highspeed.md) · [kimi-k2.6](kimi-k2.6.md) · [claude-fable-5](claude-fable-5.md)


## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
