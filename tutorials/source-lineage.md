[返回模型指南](../README.md)

# 三篇报道其实同源，如何计算独立证据数？

转载次数不能直接当作独立印证。给候选摘要加上来源链，整理一张可复核的引文表。

## 练习材料

```text
A：园方公告称新增 6 条路线。
B：据 A 报道新增 6 条。C：转引 B。D：实地走访发现 5 条已开放。
```

## 准备样本

将这四条作为模拟检索结果，记录发布者、引用对象、动词和数量。要求沿引用方向找到最初记录。

## 执行对照

先合并相同根来源，再按“新增规划”和“实际开放”分组。检查 D 是否真的反驳了 A 的表述。

## 判读结果

A、B、C 只贡献一条源证据，D 是另一种观察。不能写成三方证实开放 6 条；缺失原文时标记待核。

[deepseek-search](../models/deepseek-search.md) · [grok-4.6](../models/grok-4.6.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=source-lineage&utm_term=tutorial)
