[自测题库](practice.md) / SQL 与数据统计口径

# 最近一条记录为何不稳定

## 题目

```text
两条记录更新时间相同，ID 为 8、9。只按时间倒序取首条，能保证选中 9 吗？
```

## 参考答案

```text
不能保证
```

**常见误答**

```text
一定是 9
```

排序键出现并列。若规则是同一时刻取最大 ID，则追加 id DESC，并用两种插入顺序复测。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：跨组通过率怎样汇总](case-weighted-rate.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-latest-row&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
