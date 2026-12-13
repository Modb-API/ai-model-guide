[自测题库](practice.md) / 多步推理与约束检查

# 满减和折扣先后顺序

## 题目

```text
标价 210，先打九折，再判断是否满 200 减 20。实付多少？
```

## 参考答案

```text
189
```

**常见误答**

```text
169
```

折后 210 × 0.9 = 189，已经低于门槛。若使用原价判断会误减第二次。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：按种类分箱如何向上取整](case-box-packing.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-cart-cap&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
