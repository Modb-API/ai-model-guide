[返回模型指南](../README.md)

# 一次合格输出到底花了多少？

用合格交付数作为分母，把失败尝试和返工消耗计入同一批次，比较两条生成路径。

[English](en-cost-success.md)

## 练习材料

```text
模拟：甲 100 次共 12 元，合格 60 份；乙 100 次共 15 元，合格 90 份。
```

## 准备样本

给两组使用相同的验收规则，每个需求最多计一次交付，所有尝试的费用都留在分子中。

## 执行对照

先按调用次数比较，再分别用 12÷60、15÷90 计算合格成本。若甲再花 3 元补交 15 份，重新汇总。

## 判读结果

甲每份 0.20 元，乙约 0.167 元；补交后甲仍为 15÷75＝0.20 元。合格为零时标记无交付，不填零成本。

[minimax-m3](../models/minimax-m3.md) · [minimax-m4](../models/minimax-m4.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://kit.modbapi.com/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=cost-success&utm_term=tutorial)
