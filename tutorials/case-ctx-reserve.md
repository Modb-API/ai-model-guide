[自测题库](practice.md) / 上下文与 Token 预算

# 上下文还容得下多少正文

## 题目

```text
窗口 8192，系统说明 512，历史 2048，希望保留 1024 输出。正文最多多少？
```

## 参考答案

```text
4608
```

**常见误答**

```text
5632
```

8192 − 512 − 2048 − 1024 = 4608。若只扣已有输入，会挤掉输出额度。

## 如何复测

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

[下一题：工具描述占了多少输入空间](case-ctx-tools.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ctx-reserve&utm_term=case-md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [Token 分词与费用计算器](https://modb-api.github.io/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
