[自测题库](practice.md) / 模型盲测与评估设计

# 双评审的一致率

## 题目

```text
12 个样本，两人均通过 6 个、均拒绝 3 个，其余有分歧。原始一致率？
```

## 参考答案

```text
75%
```

**常见误答**

```text
50%
```

同意拒绝也属于一致。分子 6 + 3，分母 12；这是原始一致率，未校正随机一致。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：质量门槛和速度怎么一起比较](case-eval-gate.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-agree&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
