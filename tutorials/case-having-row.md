[自测题库](practice.md) / SQL 与数据统计口径

# 聚合前过滤与聚合后过滤

## 题目

```text
甲两笔各 6 元，乙一笔 11 元。找总额超过 10 元的客户，应该返回谁？
```

## 参考答案

```text
甲和乙
```

**常见误答**

```text
仅乙
```

先按客户求和，再用 HAVING SUM(amount)>10。若先过滤单笔金额，两笔 6 元都会消失。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：COUNT 列和 COUNT 星号的区别](case-count-null.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-having-row&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
