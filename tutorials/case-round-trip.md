[自测题库](practice.md) / 多步推理与约束检查

# 往返平均速度为何不是算术平均

## 题目

```text
去回各 60 公里，去程时速 30，回程时速 60。全程平均时速？
```

## 参考答案

```text
40 公里／小时
```

**常见误答**

```text
45 公里／小时
```

用总距离 120 除以总时长 2 + 1。两个速度持续的时间不同，不能等权平均。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：预留库存和可售库存](case-remaining-stock.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-round-trip&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
