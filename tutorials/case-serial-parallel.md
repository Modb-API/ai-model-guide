[自测题库](practice.md) / 多步推理与约束检查

# 并行任务的关键路径

## 题目

```text
准备 2 分钟后，A 跑 6 分钟，B 跑 4 分钟，可同时开始。全部完成后汇总 1 分钟。最短用时？
```

## 参考答案

```text
9 分钟
```

**常见误答**

```text
13 分钟
```

汇总要等较慢的 A。前后串行开销 3 分钟加并行段最大值 6 分钟，不能把两条分支相加。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：重叠名单如何去重计数](case-unique-people.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-serial-parallel&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
