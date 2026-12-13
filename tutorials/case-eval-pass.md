[自测题库](practice.md) / 模型盲测与评估设计

# 多次生成至少一次正确怎么算

## 题目

```text
三道题，每题生成两次，结果分别为 对错、错错、对对。按题计算至少一次正确的比例。
```

## 参考答案

```text
2/3
```

**常见误答**

```text
3/6
```

第一和第三题均有正确答案。按题先做逻辑或，再除以题数，区别于按输出逐条统计。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：最近秩法计算 P95](case-eval-p95.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-pass&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
