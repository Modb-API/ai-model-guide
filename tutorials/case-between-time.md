[自测题库](practice.md) / SQL 与数据统计口径

# 闭区间为什么重复记录午夜

## 题目

```text
事件恰在 6 月 2 日 00:00。连续两天均使用 BETWEEN 当日零点 AND 次日零点，共命中几次？
```

## 参考答案

```text
2 次
```

**常见误答**

```text
1 次
```

BETWEEN 包含两个端点。分日窗口改为时间 ≥ 起点且时间 < 下一起点，使午夜只归入新的一天。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：并列成绩后的名次如何计算](case-rank-ties.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-between-time&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
