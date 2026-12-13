[返回模型指南](../README.md)

# SSE 的多行 data 和心跳应该怎样显示？

用一条包含注释和多行正文的事件检查预览器，避免把保活信息显示成回复。

## 练习材料

```text
: ping
event: draft
data: 第一段
data: 第二段


```

## 准备样本

把样本按原样交给本地事件解析器，以空行作为派发点。分别记录事件名称和纯文本，不强制把正文转为 JSON。

## 执行对照

再把换行从 LF 改成 CRLF，逐行识别冒号开头的注释。将同一事件下的 data 值用换行连接。

## 判读结果

只收到一条 draft，正文两行，不含 ping。若出现两条气泡，把消息创建动作移到事件完成时。

[glm-5.3](../models/glm-5.3.md) · [gemini-3.6-flash](../models/gemini-3.6-flash.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=sse-multiline&utm_term=tutorial)
