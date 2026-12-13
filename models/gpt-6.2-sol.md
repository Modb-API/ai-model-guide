[模型指南](../README.md) / [图文与视频理解](../README.md#vision)

# gpt-6.2-sol：图文办公流程

GPT 6.2 Sol 可处理文本和图片，目录同时列出 Chat Completions 与 Responses 两种接口。

[在 ModbAPI 核对 gpt-6.2-sol 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.2-sol&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/gpt-6-2-sol?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.2-sol&utm_term=markdown)

## 怎么试用？

对照流程截图整理操作步骤，分别用两种接口提问，检查步骤次序和按钮名称。

## API 接入信息

模型 ID：`gpt-6.2-sol`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图文与视频理解 |
| 输入 | 文本、图片 |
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
  "model": "gpt-6.2-sol",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：对照流程截图整理操作步骤，分别用两种接口提问，检查步骤次序和按钮名称。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $2、输出 $10 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $90。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。

[GPT 兼容接口：Chat Completions 与 Responses 怎么迁移？](../tutorials/gpt-protocols.md) · [SSE 流式输出怎样跨网络分块还原一句话？](../tutorials/sse-chunks.md) · [密集物体计数：跨网格的目标怎样只算一次？](../tutorials/vision-count.md) · [从月历截图读取日期，如何排除相邻月份？](../tutorials/vision-calendar.md)

**相关条目**：[deepseek-flash](deepseek-flash.md) · [deepseek-v4.1-flash-1017](deepseek-v4.1-flash-1017.md) · [gemini-3-flash-preview](gemini-3-flash-preview.md)


## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [OpenAI 兼容接口示例](https://modb-api.github.io/openai-compatible-examples/)：对照 cURL、Python、Node.js 的请求与响应，识别普通文本、流式片段和结束事件。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://developers.openai.com/api/docs/models/gpt-6.2-sol)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
