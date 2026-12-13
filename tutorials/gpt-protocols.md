[返回模型指南](../README.md)

# GPT 兼容接口：Chat Completions 与 Responses 怎么迁移？

两种协议的文本输入和返回结构不同。仅替换 URL 容易得到参数错误。

## 准备样本

对同一模型先向 /v1/chat/completions 传 messages 数组，内容为“只回复蓝色”。读取 choices 中的消息。

## 执行对照

再向 /v1/responses 传 model 和字符串 input。按 output 中的内容类型查找文本，避免假设第一项一定是消息。

## 判读结果

两条非流式路径都通过后再迁移流式事件。保留独立解析器，分别覆盖空输出、工具调用和服务端错误。

[gpt-6.2-sol](../models/gpt-6.2-sol.md) · [gpt-6.3-astra](../models/gpt-6.3-astra.md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [OpenAI 兼容接口示例](https://modb-api.github.io/openai-compatible-examples/)：对照 cURL、Python、Node.js 的请求与响应，识别普通文本、流式片段和结束事件。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-protocols&utm_term=tutorial)
