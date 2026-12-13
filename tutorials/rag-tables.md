[返回模型指南](../README.md)

# 知识库索引表格时怎样保留列头和单位？

表格行单独进入索引后，只剩数字。给每一行补上最少的上下文，检查跨页时是否仍能解释。

## 练习材料

```text
表：寄存柜，单位元
型号  每小时  每日封顶
小柜  2  9
大柜  3  14
```

## 准备样本

先单独拿出“大柜 3 14”，提问一天最多多少钱，记录读者无法确定的列义。

## 执行对照

将行改写为“寄存柜／大柜／每小时 3 元／每日封顶 14 元”，保留页码和表名，再问上限与小时价。

## 判读结果

答案应分别为 14 元和 3 元。调换两列及对应数值再试，若结果颠倒，检查转换时是否按固定位置套表头。

[deepseek-ocr](../models/deepseek-ocr.md) · [gemini-3.5-flash](../models/gemini-3.5-flash.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=rag-tables&utm_term=tutorial)
