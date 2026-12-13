[自测题库](practice.md) / 多步推理与约束检查

# 偶数个用时如何求中位数

## 题目

```text
四次耗时 12、4、9、55 秒，按常规定义取中位数。
```

## 参考答案

```text
10.5 秒
```

**常见误答**

```text
20 秒
```

升序为 4、9、12、55。中间两项的平均数为 10.5；20 是四项算术平均，受长尾影响。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：并行任务的关键路径](case-serial-parallel.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-median-even&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
