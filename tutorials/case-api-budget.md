[自测题库](practice.md) / 流式响应与调用排错

# 总超时如何限制下一次尝试

## 题目

```text
端到端预算 12 秒，首次请求耗时 8 秒，退避 3 秒。下一次尝试最多还剩多久？
```

## 参考答案

```text
1 秒
```

**常见误答**

```text
4 秒
```

退避也消耗总预算。用截止时刻减当前时刻；若剩余不足最低调用时间则直接结束。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：SSE 数据行与事件边界](case-sse-blank.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-api-budget&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
