[返回模型指南](../README.md)

# 用户说“小票”，知识库写“购物凭证”，怎么召回？

用一张小词表改写查询，同时保留原词，观察扩展后是否混入无关结果。

## 练习材料

```text
问题：小票丢了能补吗？
D1 购物凭证补办；D2 车票补办；D3 购物凭证保存
```

## 准备样本

用完整词组匹配跑一次，记录是否找到 D1。让模型只扩展“小票”和“补”，商品场景保持不变。

## 执行对照

用“购物凭证＋补办”两词同时命中作为筛选，再对“车票丢了”做反例，检查词表适用范围。

## 判读结果

首问应定位 D1；标题只能证明有补办说明，不能据此承诺可补。若返回 D2，去掉只含“票”的宽泛扩展。

[deepseek-v4.1-flash](../models/deepseek-v4.1-flash.md) · [gemini-3.8-flash](../models/gemini-3.8-flash.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=query-alias&utm_term=tutorial)
