[返回模型指南](../README.md)

# 用户切换会话后，怎样隔离迟到的文本片段？

取消请求和最后一段回复可能同时发生。用两次生成的交错轨迹测试界面能否保持正确归属。

## 练习材料

```text
A1 文本“旧” → 停止 A1 → 开始 B1 → B1 文本“新” → A1 文本“尾”
```

## 准备样本

在模拟界面为每次生成分配独立编号，日志写明编号、事件和当前会话。先复现所有文本都追加到当前窗口的错误。

## 执行对照

停止时封存 A1，并通知传输层取消。收到新片段先查编号和状态，再决定更新哪个消息对象。

## 判读结果

A1 保留“旧”并标为已停止，B1 只有“新”。再在 A 会话开启 A2，确认迟到片段不会仅凭会话相同混入。

[kimi-k3](../models/kimi-k3.md) · [gpt-5.6-terra](../models/gpt-5.6-terra.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=stream-cancel&utm_term=tutorial)
