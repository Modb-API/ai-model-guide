[模型指南](../README.md) / [对话与推理](../README.md#chat)

# gemini-4-hydrogen-tiered-high：分级长流程推理

Gemini 4 Hydrogen Tiered High 可用于难度随阶段变化的代理任务，适合观察工作量如何分布。

[在 ModbAPI 核对 gemini-4-hydrogen-tiered-high 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-tiered-high&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/gemini-4-hydrogen-tiered-high?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-tiered-high&utm_term=markdown)

## 怎么试用？

先归类项目问题，再为阻塞项安排修复顺序，分别记录两阶段耗时和遗漏项。

## API 接入信息

模型 ID：`gemini-4-hydrogen-tiered-high`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 文本 |

接口路径：

- `/v1beta/models/gemini-4-hydrogen-tiered-high:generateContent`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、gemini

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "gemini-4-hydrogen-tiered-high",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：先归类项目问题，再为阻塞项安排修复顺序，分别记录两阶段耗时和遗漏项。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。



**相关条目**：[gemini-4-hydrogen-high](gemini-4-hydrogen-high.md) · [gemini-4-hydrogen-tiered-xhigh](gemini-4-hydrogen-tiered-xhigh.md) · [gemini-4-hydrogen](gemini-4-hydrogen.md)


## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
