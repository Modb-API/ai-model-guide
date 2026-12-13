[自测题库](practice.md) / 模型盲测与评估设计

# 示例与测试集重复会有什么影响

## 题目

```text
评测有 50 道题，其中 8 道连答案都在提示词中出现。移除直接重复后剩几道？
```

## 参考答案

```text
42 道
```

**常见误答**

```text
50 道
```

明确出现过答案的样本无法检验独立解题能力。先剔除八道，再检查其余题是否有近似改写。

## 如何复测

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

[下一题：比较两版模型的净提升](case-eval-delta.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-eval-leak&utm_term=case-md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
