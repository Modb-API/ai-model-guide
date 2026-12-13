[自测题库](practice.md) / 上下文与 Token 预算

# 对话裁剪要删几轮

## 题目

```text
超出 350，最早三轮分别占 200、175、600。只能从最早开始按整轮删。至少删几轮？
```

## 参考答案

```text
2 轮
```

**常见误答**

```text
1 轮
```

首轮不足 350，两轮累计 375，已满足要求。直接删最大轮违反从最早开始的顺序。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：能放下几段检索片段](case-ctx-retrieval.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-turn&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
