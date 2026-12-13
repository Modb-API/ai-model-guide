[返回模型指南](../README.md)

# 流结束后才有用量，怎样避免空白气泡？

用简化事件回放测试显示与统计分工。末尾没有正文的统计事件仍需处理。

[English](en-usage-tail.md)

## 练习材料

```text
{"delta":"好"}
{"finish":"stop"}
{"usage":{"in":12,"out":3}}
```

## 准备样本

把三行当作应用内部事件，不假设上游固定采用此格式。给消息内容、生成状态和用量各留一个位置。

## 执行对照

逐行回放，收到 finish 时停止打字动画，继续消费统计事件。再删去最后一行运行一次。

## 判读结果

完整记录只显示一个“好”，用量合计 15。缺统计时显示未知，若显示零，检查初始值是否掩盖了缺失状态。

[gpt-6.1-sol](../models/gpt-6.1-sol.md) · [grok-4.7](../models/grok-4.7.md)

## 配套工具

- [API 请求组装台](https://kit.modbapi.com/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://kit.modbapi.com/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://kit.modbapi.com/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=usage-tail&utm_term=tutorial)
