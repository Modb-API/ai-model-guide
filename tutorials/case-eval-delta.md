[自测题库](practice.md) / 模型盲测与评估设计

# 比较两版模型的净提升

## 题目

```text
同样 100 道题，新版把 8 道错题答对，又把 3 道对题答错。准确率净变化？
```

## 参考答案

```text
提高 5 个百分点
```

**常见误答**

```text
提高 8 个百分点
```

对比配对结果，修复数减退化数是 5。只看修复数量会隐藏回归。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：双评审的一致率](case-eval-agree.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-delta&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
