[自测题库](practice.md) / SQL 与数据统计口径

# LEFT JOIN 后为什么少了客户

## 题目

```text
A 有已付订单，B 没订单。左连接后 WHERE orders.state='paid'，返回几个客户？
```

## 参考答案

```text
1
```

**常见误答**

```text
2
```

B 的状态为空，无法通过 WHERE。若要保留没有已付订单的客户，把状态条件移入连接条件。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：订单关联明细后金额翻倍](case-join-fanout.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-left-filter&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
