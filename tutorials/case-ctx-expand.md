[自测题库](practice.md) / 上下文与 Token 预算

# 把短标签换成详细说明的代价

## 题目

```text
20 条记录，每条标签由 3 Token 改为 15 Token，其余不变。额外占多少？
```

## 参考答案

```text
240
```

**常见误答**

```text
300
```

只统计每条的净增量 12。300 是新标签总量，未扣除原本就占用的 60。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：批次总量等于单条窗口吗](case-ctx-batch.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-expand&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
