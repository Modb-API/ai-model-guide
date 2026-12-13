[自测题库](practice.md) / 多步推理与约束检查

# 按种类分箱如何向上取整

## 题目

```text
红杯 7 个、蓝杯 5 个，每箱 4 个且不能混装。至少需要几箱？
```

## 参考答案

```text
4 箱
```

**常见误答**

```text
3 箱
```

红杯需要 2 箱，蓝杯也要 2 箱。把总数 12 直接除以 4 会违反颜色隔离条件。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：往返平均速度为何不是算术平均](case-round-trip.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-box-packing&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
