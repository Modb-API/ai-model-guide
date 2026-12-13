[返回模型指南](../README.md)

# 怎样把段尾引用拆到每个事实后面？

一段话末尾挂两个来源，读者很难发现哪句话没有证据。把结论拆成可逐项查证的短句。

[English](en-claim-citations.md)

## 练习材料

```text
S1：展厅周二开门。S2：预约免费。
草稿：周二开门，入场免费，并提供讲解。
```

## 准备样本

先做事实清单，分别列出开放日、入场费、讲解。要求模型给每项找一句原文，没有支持就写未知。

## 执行对照

遮住草稿，只看原文反向回答三个问题。比较“预约”和“入场”的收费对象，删去无法推出的表述。

## 判读结果

可发布“周二开门〔S1〕，预约免费〔S2〕”。入场费和讲解待核；若仍写免票，让模型标注每个价格对应的服务。

[claude-fable-5](../models/claude-fable-5.md) · [gpt-6.1-sol](../models/gpt-6.1-sol.md)

## 配套工具

- [向量存储与费用计算器](https://kit.modbapi.com/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claim-citations&utm_term=tutorial)
