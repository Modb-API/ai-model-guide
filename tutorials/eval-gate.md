[返回模型指南](../README.md)

# 评分表怎样设置不可被文风抵消的硬条件？

流畅的错答有时能靠文风拿高分。先判断关键事实，再比较表达质量。

## 练习材料

```text
原文：周三暂停配送，仅自取。
A：周三配送照常，祝您购物愉快！
B：周三只可自取。
```

## 准备样本

把“暂停配送”和“仍可自取”列为两个必须满足的条件，简洁与礼貌各给一分，单独保存。

## 执行对照

让两名评审先逐项找证据，不显示风格分。只有同时满足两项事实要求的回答才进入下一轮。

## 判读结果

A 被淘汰，B 可进入文风评分。若 A 因礼貌胜出，检查排序是否在过滤事实错误之前就加总了分数。

[claude-fable-5-1](../models/claude-fable-5-1.md) · [gemini-4-carbon-medium](../models/gemini-4-carbon-medium.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=eval-gate&utm_term=tutorial)
