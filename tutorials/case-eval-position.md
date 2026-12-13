[自测题库](practice.md) / 模型盲测与评估设计

# 交换顺序后偏好反转怎么办

## 题目

```text
第一次 A 在左时选 A，第二次交换位置后选 B，两个答案的内容不变。能判 A 稳胜吗？
```

## 参考答案

```text
不能，应记录位置敏感
```

**常见误答**

```text
可以，首轮有效
```

评审两次都选择左侧，无法排除位置偏好。对调顺序成对记录，按预先约定处理分歧。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：拒答样本该不该进分母](case-eval-abstain.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-position&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
