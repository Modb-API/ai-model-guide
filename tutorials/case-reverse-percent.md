[自测题库](practice.md) / 多步推理与约束检查

# 恢复原价需要涨多少

## 题目

```text
数值从 100 降至 80，再恢复到 100。第二段相对涨幅是多少？
```

## 参考答案

```text
25%
```

**常见误答**

```text
20%
```

第二段的基数已经变为 80。差额 20 除以 80 得 0.25，不能沿用最初的分母。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：轮值表的余数陷阱](case-cyclic-duty.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-reverse-percent&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
