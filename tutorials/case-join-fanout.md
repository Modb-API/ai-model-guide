[自测题库](practice.md) / SQL 与数据统计口径

# 订单关联明细后金额翻倍

## 题目

```text
一笔 80 元订单有三行明细，内连接后直接 SUM(订单金额) 得到多少？
```

## 参考答案

```text
240 元
```

**常见误答**

```text
80 元
```

父记录被重复三次。先按订单聚合明细再连接；按金额去重会误合并不同的同价订单。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：合并日志怎样保留重复事件](case-union-dupes.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-join-fanout&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
