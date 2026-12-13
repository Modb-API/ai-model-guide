[返回模型指南](../README.md)

# 密集物体计数：跨网格的目标怎样只算一次？

分区计数能减轻拥挤，但跨线物体会重复。用中心点归属规则统一标注方式。

## 练习材料

```text
画布 600×400，在 x=300 处分栏。三个圆心 x=100、300、480，半径均为 40。
```

## 准备样本

将三个圆放在同一水平线上。约定圆心在线上的归右栏，让模型分别列出左右栏的圆心位置。

## 执行对照

先让两栏独立按可见部分计数，再给整体图按圆心计数。将中间圆向左移动 10 像素后重试。

## 判读结果

初始左 1 右 2，移动后左 2 右 1，总数都为 3。若得到 4，检查是否把两边露出的半圆各算了一次。

[gpt-6.2-sol](../models/gpt-6.2-sol.md) · [gemini-3.5-flash](../models/gemini-3.5-flash.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-count&utm_term=tutorial)
