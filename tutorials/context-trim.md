[返回模型指南](../README.md)

# 长资料超过输入预算，如何保留关键证据？

在固定预算内选择能覆盖问题的段落，避免只按原文位置截取。用模拟计数展示取舍。

## 练习材料

```text
总量 1000，指令 150，预留回答 250。
段 A 背景 400，B 开放日 260，C 闭馆例外 310。
```

## 准备样本

用同一计数单位相减，资料最多占 600。问题是“节假日碰到开放日能去吗”，给三个段落标出用途。

## 执行对照

先按顺序装入完整段落，再按问题要求优先装入 B、C。让模型列出还缺哪类证据，比较覆盖情况。

## 判读结果

B＋C 占 570，余 30。正式拼接还要计入分隔符与来源标记；若超量，先压缩背景或冗余措辞，保留例外原文。

[gemini-4-hydrogen-high](../models/gemini-4-hydrogen-high.md) · [kimi-k3](../models/kimi-k3.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=context-trim&utm_term=tutorial)
