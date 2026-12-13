[返回模型指南](../README.md)

# 首字慢还是生成慢？用四个时间点拆开测

收到响应头不等于用户已经读到文字。用同一个时钟对比连接、首段文本和结束时间。

## 练习材料

```text
发起 0 ms；收到头部 120 ms；首段可见文本 750 ms；末段 2350 ms。
```

## 准备样本

在本地记录四种事件，忽略空片段与纯状态通知。用同一段录制输出分别模拟即时显示和整段显示。

## 执行对照

计算头部到首段的等待、首段到末段的跨度，并记录界面首次出现非空正文的时刻。

## 判读结果

两段分别为 630 和 1600 ms。整段显示最早在 2350 ms 看到内容。若报告首字只需 120 ms，检查埋点触发条件。

[gemini-3.8-flash-tiered](../models/gemini-3.8-flash-tiered.md) · [claude-haiku-5-5](../models/claude-haiku-5-5.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=latency-clock&utm_term=tutorial)
