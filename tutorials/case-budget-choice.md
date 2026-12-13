[自测题库](practice.md) / 多步推理与约束检查

# 带硬性门槛的方案筛选

## 题目

```text
要求费用不超过 8、准确率至少 90%。A 为 6 和 89%，B 为 8 和 90%。哪项可行？
```

## 参考答案

```text
仅 B
```

**常见误答**

```text
仅 A
```

先逐项检查两个包含等号的条件。A 虽便宜但未达到准确率下限，不能进入后续排序。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：依赖关系如何确定执行顺序](case-queue-order.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-budget-choice&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
