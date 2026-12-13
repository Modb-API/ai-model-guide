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
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-protocols&utm_term=tutorial)
