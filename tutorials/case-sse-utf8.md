[自测题库](practice.md) / 流式响应与调用排错

# 中文字符跨字节块乱码

## 题目

```text
“中”的 UTF-8 字节 E4 B8 AD 在 B8 后分块。怎样解码才能保留原字？
```

## 参考答案

```text
保留解码器状态直到下一块
```

**常见误答**

```text
分别解码再拼接
```

前两字节不足以组成完整字符。复用流式解码器，最后刷新缓冲区，检查结果恰为一个“中”。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：结束标志为什么引发解析错误](case-sse-done.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-sse-utf8&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
