[自测题库](practice.md) / 流式响应与调用排错

# 返回 HTML 为何报 JSON 错误

## 题目

```text
状态 200，响应类型 text/html，正文从 <!doctype html> 开始。优先检查哪里？
```

## 参考答案

```text
请求路径与重定向结果
```

**常见误答**

```text
模型输出格式
```

响应是网页文档。比对实际到达的地址与期望 API 路径，确认响应类型后再交给解析器。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：总超时如何限制下一次尝试](case-api-budget.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-api-mime&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
