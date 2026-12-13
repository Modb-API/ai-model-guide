[自测题库](practice.md) / 模型盲测与评估设计

# 质量门槛和速度怎么一起比较

## 题目

```text
先要求正确率至少 95%，再选耗时短的。甲 94% 和 1 秒，乙 96% 和 2 秒。选谁？
```

## 参考答案

```text
乙
```

**常见误答**

```text
甲
```

甲在硬性门槛处已出局。只有满足正确率下限的候选才参与耗时排序。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：含平局的胜率怎么计算](case-eval-tie.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-gate&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
