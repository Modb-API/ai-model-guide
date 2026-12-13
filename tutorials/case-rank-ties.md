[自测题库](practice.md) / SQL 与数据统计口径

# 并列成绩后的名次如何计算

## 题目

```text
分数 95、95、80，按分数降序。80 的 RANK 和 DENSE_RANK 分别是多少？
```

## 参考答案

```text
3 和 2
```

**常见误答**

```text
2 和 2
```

前面有两行更高分，但只有一种更高的分值。前者按行留空位，后者按不同分值连续编号。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：最近一条记录为何不稳定](case-latest-row.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rank-ties&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
