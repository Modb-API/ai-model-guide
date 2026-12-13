[自测题库](practice.md) / 上下文与 Token 预算

# 工具描述占了多少输入空间

## 题目

```text
工具定义各 180，共 5 个；用户输入 600，其他开销忽略。总输入是多少？
```

## 参考答案

```text
1500
```

**常见误答**

```text
780
```

每个定义都随请求发送。先算 5 × 180，再加 600；只执行一次工具不代表只发送一个定义。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：整段历史重传的累计输入](case-ctx-history.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-tools&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
