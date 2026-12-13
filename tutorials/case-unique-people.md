[自测题库](practice.md) / 多步推理与约束检查

# 重叠名单如何去重计数

## 题目

```text
活动 A 有 21 人，B 有 18 人，其中 7 人都来过。至少参加一次的有几人？
```

## 参考答案

```text
32 人
```

**常见误答**

```text
25 人
```

相加后交集被计算两次，减一次 7 即可。若减两次得到的是恰好参加一次的人数。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：恢复原价需要涨多少](case-reverse-percent.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-unique-people&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
