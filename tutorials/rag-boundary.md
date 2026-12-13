[返回模型指南](../README.md)

# RAG 分块把条件切断了，怎样找回例外条款？

答案只引用了前半句时，先检查检索片段是否完整。用一段短规则复现断句造成的误答。

[English](en-rag-boundary.md)

## 练习材料

```text
P1 大部分普通展品可以拍照。
P2 但标有红点的作品除外。
问：带红点的普通展品可以拍吗？
```

## 准备样本

把两句存成独立段落。第一轮只给模型 P1，约定必须在材料能覆盖全部条件时才下结论。

## 执行对照

第二轮取命中段的相邻段，连同编号一起送入。比较两轮输入中是否出现“红点”，再检查回答。

## 判读结果

首轮应提示依据不足，补齐后应答不可拍并引 P1、P2。若两段都在仍答错，改为先列例外再匹配对象。

[deepseek-v4-pro](../models/deepseek-v4-pro.md) · [kimi-k3](../models/kimi-k3.md)

## 配套工具

- [向量存储与费用计算器](https://kit.modbapi.com/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=rag-boundary&utm_term=tutorial)
