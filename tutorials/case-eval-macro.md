[自测题库](practice.md) / 模型盲测与评估设计

# 宏平均如何看待小类别

## 题目

```text
两类召回率分别 100% 和 50%，样本量 90 和 10。宏平均召回率是多少？
```

## 参考答案

```text
75%
```

**常见误答**

```text
95%
```

宏平均让每个类别权重相同。按样本量加权会使第一类主导，得到 95%。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：精确率与召回率怎样合成 F1](case-eval-f1.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-macro&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
