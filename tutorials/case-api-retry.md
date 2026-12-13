[自测题库](practice.md) / 流式响应与调用排错

# 退避重试的总次数

## 题目

```text
规则为首次调用后最多重试三次，间隔依次 1、2、4 秒。若一直失败，共调用几次、等待多久？
```

## 参考答案

```text
4 次，7 秒
```

**常见误答**

```text
3 次，4 秒
```

初次不算重试。累计等待为三段之和，实际总用时还要加上各次调用耗时。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：返回 HTML 为何报 JSON 错误](case-api-mime.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-api-retry&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
