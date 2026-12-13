[自测题库](practice.md) / 上下文与 Token 预算

# 输出上限和剩余窗口谁优先

## 题目

```text
可用窗口还剩 3000，单次输出上限 2048，用户请求 2500。可行上界是多少？
```

## 参考答案

```text
2048
```

**常见误答**

```text
2500
```

同时满足三条限制要取最小值。即使总窗口充足，单独的输出上限仍有效。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：安全余量应该从哪里扣](case-ctx-margin.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-ceiling&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
