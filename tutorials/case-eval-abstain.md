[自测题库](practice.md) / 模型盲测与评估设计

# 拒答样本该不该进分母

## 题目

```text
20 道必须作答的题，答对 15，答错 2，拒答 3。按全部题计准确率。
```

## 参考答案

```text
75%
```

**常见误答**

```text
约 88.2%
```

分母包括三道拒答。15/17 只反映已作答题目的准确率，需与覆盖率一起解读。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：宏平均如何看待小类别](case-eval-macro.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-abstain&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
