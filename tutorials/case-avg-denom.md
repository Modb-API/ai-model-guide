[自测题库](practice.md) / SQL 与数据统计口径

# AVG 的分母包含缺失记录吗

## 题目

```text
样本为 2、4、NULL。直接取 AVG(x) 是多少？
```

## 参考答案

```text
3
```

**常见误答**

```text
2
```

有效和为 6，有效数量为 2。只有业务明确缺失按零处理时才应先用 COALESCE 补零。

## 如何复测

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

[下一题：闭区间为什么重复记录午夜](case-between-time.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-avg-denom&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
