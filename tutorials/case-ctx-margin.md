[自测题库](practice.md) / 上下文与 Token 预算

# 安全余量应该从哪里扣

## 题目

```text
窗口 10000，规定总窗口的 10% 留空，另预留 2000 输出。输入上限？
```

## 参考答案

```text
7000
```

**常见误答**

```text
7200
```

余量按整个窗口计算为 1000，不能先扣输出再取百分比。最后用 7000 + 2000 + 1000 验算。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：缓存命中能否减少窗口占用](case-ctx-cache.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-margin&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
