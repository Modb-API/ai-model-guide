[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# gpt-6.3-astra：代码与视觉验收

GPT 6.3 Astra 面向复杂编程和视觉设计，可结合界面截图与代码逐步检查实施结果。

[在 ModbAPI 核对 gpt-6.3-astra 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.3-astra&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/gpt-6-3-astra?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.3-astra&utm_term=markdown)

## 怎么试用？

根据设计稿调整仪表盘，分别对照桌面与窄屏截图，逐个核查布局偏差和标签溢出。

## API 接入信息

模型 ID：`gpt-6.3-astra`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |
| 输入 | 文本、图片、音频 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`
- `/v1/responses`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "gpt-6.3-astra",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：根据设计稿调整仪表盘，分别对照桌面与窄屏截图，逐个核查布局偏差和标签溢出。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $8、输出 $40 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $360。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[GPT 兼容接口：Chat Completions 与 Responses 怎么迁移？](../tutorials/gpt-protocols.md) · [接入两种响应格式：怎样提取多段正文？](../tutorials/response-shapes.md) · [Python 浅拷贝为什么会污染下一次请求？](../tutorials/code-copy.md) · [搜索框旧结果覆盖新结果，怎样稳定复现？](../tutorials/code-async.md)

**相关条目**：[gpt-6-astra](gpt-6-astra.md) · [gpt-6.2-astra](gpt-6.2-astra.md) · [gpt-6.1-terra](gpt-6.1-terra.md)


## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [OpenAI 兼容接口示例](https://modb-api.github.io/openai-compatible-examples/)：对照 cURL、Python、Node.js 的请求与响应，识别普通文本、流式片段和结束事件。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
