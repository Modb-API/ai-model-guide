[返回模型指南](../README.md)

# 并发批处理乱序返回，怎样对齐原始行？

重复文本和失败行会破坏按内容匹配的办法。用稳定的行标识组装能直接回填的表格。

## 练习材料

```text
输入：r1 梨、r2 桃、r3 梨。
返回顺序：r3 成功、r1 成功、r2 超时。
```

## 准备样本

发出前保存行号与原始顺序，给两行梨分配不同标识。模拟回调只更新标识对应的状态。

## 执行对照

故意再投递一次 r3 成功事件，按原始行序输出表格，然后只为 r2 补录成功结果。

## 判读结果

首轮三行状态为成功、超时、成功，补录后仍是三行。若第一行被覆盖，检查映射表是否错用水果名作为键。

[kimi-k3.1-pro-highspeed](../models/kimi-k3.1-pro-highspeed.md) · [glm-5.3](../models/glm-5.3.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=batch-order&utm_term=tutorial)
