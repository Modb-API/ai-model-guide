[自测题库](practice.md) / 上下文与 Token 预算

# 滑动窗口重复发送了多少

## 题目

```text
三段各 500，相邻段重叠 100，首尾不重叠。覆盖多少不同 Token？
```

## 参考答案

```text
1300
```

**常见误答**

```text
1200
```

三段只有两个相邻边界。总长 1500 减去 2 × 100，不能每段都减一次。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：把短标签换成详细说明的代价](case-ctx-expand.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-overlap&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
