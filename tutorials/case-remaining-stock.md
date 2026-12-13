[自测题库](practice.md) / 多步推理与约束检查

# 预留库存和可售库存

## 题目

```text
仓库实存 40 件，其中 8 件已预留。取消其中 3 件预留，无出库。还可售多少件？
```

## 参考答案

```text
35 件
```

**常见误答**

```text
43 件
```

预留余额变成 5，实存没增加。可售量按实存减剩余预留计算，释放并非新入库。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：固定时差下的跨日会议](case-clock-zone.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-remaining-stock&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
