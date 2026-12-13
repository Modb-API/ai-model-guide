[自测题库](practice.md) / 多步推理与约束检查

# 排班交集有多长

## 题目

```text
甲 09:15–12:00，乙 10:40–13:20。两人能同时值班多少分钟？
```

## 参考答案

```text
80 分钟
```

**常见误答**

```text
165 分钟
```

交集从较晚的开始时间 10:40 算到较早的结束时间 12:00。165 分钟是甲的整段时间。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：满减和折扣先后顺序](case-cart-cap.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-shift-cover&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
