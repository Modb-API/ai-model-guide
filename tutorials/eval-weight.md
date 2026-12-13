[返回模型指南](../README.md)

# 小样本任务和大样本任务怎样合并评分？

按题平均和按任务平均可能给出相反的排名。用两种汇总方式解释为什么换了权重就换了赢家。

[English](en-eval-weight.md)

## 练习材料

```text
摘要 90 题，抽取 10 题。甲答对 81、4；乙答对 72、9。
```

## 准备样本

先按任务写出甲的正确率 90%、40% 和乙的 80%、90%。保留分子与分母，避免只存最后的百分比。

## 执行对照

每题同权时直接合计答对数；两个任务同权时将各任务正确率取均值。把两列并排展示。

## 判读结果

按题甲 85% 高于乙 81%；按任务甲 65% 低于乙 85%。上线前按预期业务构成选权重，并保留分项结果。

[grok-4.7](../models/grok-4.7.md) · [gemini-4-hydrogen-medium](../models/gemini-4-hydrogen-medium.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://kit.modbapi.com/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=eval-weight&utm_term=tutorial)
