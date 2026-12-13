[自测题库](practice.md) / 上下文与 Token 预算

# 压缩到原文的四分之一意味着什么

## 题目

```text
8000 Token 报告压缩到原来的 25%。最终长度和节省比例是多少？
```

## 参考答案

```text
2000，节省 75%
```

**常见误答**

```text
6000，节省 25%
```

“压缩到”描述剩余占比。保留 8000 × 0.25，节省部分用 1 减剩余比例。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：上下文还容得下多少正文](case-ctx-reserve.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-ratio&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
