[返回模型指南](../README.md)

# 柱状图纵轴从 90 开始，怎样避免夸大差距？

短柱和长柱看似相差三倍，实际数值可能只差十几个百分点。把读轴和计算分成两步。

[English](en-vision-axis.md)

## 练习材料

```text
柱状图：纵轴起点 90，刻度间隔 5。甲 95，乙 105。
```

## 准备样本

在表格中画图，隐藏数值标签但保留刻度。先让模型报告最低刻度和两柱顶端对应的数值。

## 执行对照

分别问可见柱高比和乙相对甲的增幅。再把纵轴起点设为零，对照两次读数与解释。

## 判读结果

截断图可见高度比为 15:5，实际增幅为 10÷95，约 10.53%。若说增长两倍，要求写出分母代表的原值。

[kimi-k3.1-pro](../models/kimi-k3.1-pro.md) · [gemini-3-pro-preview](../models/gemini-3-pro-preview.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://kit.modbapi.com/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-axis&utm_term=tutorial)
