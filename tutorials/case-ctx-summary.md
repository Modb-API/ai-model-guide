[自测题库](practice.md) / 上下文与 Token 预算

# 摘要替换历史能净省多少

## 题目

```text
原历史 3600，替换成 500 摘要并额外保留 800 原文。净减少多少？
```

## 参考答案

```text
2300
```

**常见误答**

```text
3100
```

新历史由摘要和保留原文组成，共 1300。若只扣摘要会高估节省量 800。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：对话裁剪要删几轮](case-ctx-turn.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-summary&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
