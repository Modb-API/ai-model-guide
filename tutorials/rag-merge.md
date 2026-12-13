[返回模型指南](../README.md)

# 多文档问答：怎样把班次和站台准确关联？

答案需要两次查找时，先保存中间键，避免把相同目的地的班次接错。

## 练习材料

```text
时刻表：去海港 09:00 为 T2，10:00 为 T3。
站台表：T3 在 5 号，T2 在 7 号。
```

## 准备样本

问“上午九点去海港在哪上车”。让模型先只读时刻表，返回唯一班次及时间，再按班次找站台。

## 执行对照

倒置站台表的顺序复跑。随后删掉 T2 的站台行，要求仍显示已确定的班次和缺失信息。

## 判读结果

完整答案为 T2、7 号，缺行时站台未知。若变成 5 号，检查是否按行序拼接，改用班次等值关联。

[kimi-k3](../models/kimi-k3.md) · [claude-opus-4-6](../models/claude-opus-4-6.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=rag-merge&utm_term=tutorial)
