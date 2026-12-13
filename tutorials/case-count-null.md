[自测题库](practice.md) / SQL 与数据统计口径

# COUNT 列和 COUNT 星号的区别

## 题目

```text
三行评分分别为 0、NULL、5。SELECT COUNT(score),COUNT(*) 的结果？
```

## 参考答案

```text
2, 3
```

**常见误答**

```text
1, 3
```

列计数跳过 NULL 但保留零，星号计所有行。零分不能当成没有评分。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：LEFT JOIN 后为什么少了客户](case-left-filter.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-count-null&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
