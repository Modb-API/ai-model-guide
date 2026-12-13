[返回模型指南](../README.md)

# 从月历截图读取日期，如何排除相邻月份？

月视图常同时出现两个相同日号。用带灰色补位日期的简图测试跨月归属。

## 练习材料

```text
标题：4 月。首行：灰 30、灰 31、1、2、3、4、5。
末行：27、28、29、30、灰 1、灰 2、灰 3。
```

## 准备样本

按周一到周日排成七列，中间补齐日期。在末行灰色 1 下加蓝点，先让模型描述蓝点所在行列。

## 执行对照

提供图例“灰色为相邻月”，要求结合所在行判断月份；再将蓝点移到首行的 1 下。

## 判读结果

第一次为 5 月 1 日，第二次为 4 月 1 日。若总是回答 4 月，裁出完整首尾周，保留标题和图例再试。

[gemini-3.5-flash](../models/gemini-3.5-flash.md) · [gpt-6.2-sol](../models/gpt-6.2-sol.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-calendar&utm_term=tutorial)
