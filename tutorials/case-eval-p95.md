[自测题库](practice.md) / 模型盲测与评估设计

# 最近秩法计算 P95

## 题目

```text
20 次延迟排序后依次为 1 到 20 秒。用 ceil(0.95 × n) 作为从 1 开始的名次。P95 是多少？
```

## 参考答案

```text
19 秒
```

**常见误答**

```text
20 秒
```

0.95 × 20 恰为 19，不再加一。若用数组读取，对应零起下标 18。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：怎样比较只跑了一部分的模型](case-eval-pair.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-p95&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
