[自测题库](practice.md) / 流式响应与调用排错

# 网络分片恰好切开 JSON

## 题目

```text
一条事件的 data 内容按两块到达：{"n": 和 12}，之后才有空行。何时解析？
```

## 参考答案

```text
事件拼完整后
```

**常见误答**

```text
每块单独解析
```

网络读取边界不等于消息边界。先缓存残余文本，遇完整事件后再解析得到数字 12。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：中文字符跨字节块乱码](case-sse-utf8.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-sse-split&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
