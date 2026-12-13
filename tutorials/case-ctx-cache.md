[自测题库](practice.md) / 上下文与 Token 预算

# 缓存命中能否减少窗口占用

## 题目

```text
输入 5000 中有 4000 命中缓存，题设缓存只改变价格。窗口中输入占多少？
```

## 参考答案

```text
5000
```

**常见误答**

```text
1000
```

缓存复用计算，但全部上下文仍参与本轮推理。1000 只是未命中的输入数。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：滑动窗口重复发送了多少](case-ctx-overlap.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-cache&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
