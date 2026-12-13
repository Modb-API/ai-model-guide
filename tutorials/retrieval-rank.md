[返回模型指南](../README.md)

# 怎样用三条查询判断重排是否有用？

把答案生成暂时拿掉，只看第一条有用资料排在第几位。用倒数排名比较两种检索方案。

## 练习材料

```text
三问正确文档依次为 A、B、C。
原排序：XA、YB、ZX。重排：AX、BY、ZX。
```

## 准备样本

限定只看展示的候选，命中记第一处位置的倒数，缺失记零。让模型先逐问标位置，再由表格算平均。

## 执行对照

原排序得 1/2、1/2、0；重排得 1、1、0。检查第三问的候选集中是否有 C，再决定改哪一层。

## 判读结果

均值从 1/3 升至 2/3，覆盖仍为 2/3。第三问需先召回 C；若有人给缺失项记 1/3，重新检查评分条件。

[gpt-6-sol](../models/gpt-6-sol.md) · [glm-5.3](../models/glm-5.3.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=retrieval-rank&utm_term=tutorial)
