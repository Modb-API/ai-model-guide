[自测题库](practice.md) / 多步推理与约束检查

# 固定时差下的跨日会议

## 题目

```text
线上会议为 12 月 31 日 18:30 UTC。换到 UTC+8 是哪一天几点？
```

## 参考答案

```text
次年 1 月 1 日 02:30
```

**常见误答**

```text
12 月 31 日 02:30
```

先加八小时得 26:30，减去 24 小时并把日期推到下一年，不能只调整钟面。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：偶数个用时如何求中位数](case-median-even.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-clock-zone&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
