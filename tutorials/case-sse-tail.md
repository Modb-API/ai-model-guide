[自测题库](practice.md) / 流式响应与调用排错

# 断流能否判定完整成功

## 题目

```text
业务协议要求结束事件。已收到三段正文后连接断开，没有结束事件。该如何标记？
```

## 参考答案

```text
部分结果，未确认完成
```

**常见误答**

```text
完整成功
```

保留已有正文用于排查，记录结束标志缺失。统计成功率时不能只看有没有返回文字。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：异步受理和最终成功](case-api-accepted.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-sse-tail&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
