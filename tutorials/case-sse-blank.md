[自测题库](practice.md) / 流式响应与调用排错

# SSE 数据行与事件边界

## 题目

```text
依次收到 data: A、data: B、空行。这构成几个 SSE 消息事件？
```

## 参考答案

```text
1 个
```

**常见误答**

```text
2 个
```

空行才触发当前消息派发。两个 data 字段按顺序以换行连接，事件内容为两行文本。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：心跳行会生成模型内容吗](case-sse-comment.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-sse-blank&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
