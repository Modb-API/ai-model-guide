[自测题库](practice.md) / SQL 与数据统计口径

# 跨组通过率怎样汇总

## 题目

```text
A 组测试 1 次、通过 1 次，B 组测试 9 次、通过 3 次。合并后的通过率？
```

## 参考答案

```text
40%
```

**常见误答**

```text
约 66.7%
```

分子相加为 4，分母相加为 10。平均两组百分比相当于假设两组样本量相同。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：GROUP BY 缺失类别如何分组](case-group-null.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-weighted-rate&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
