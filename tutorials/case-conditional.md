[自测题库](practice.md) / 信息提取与证据定位

# 提取有前提的发布计划

## 题目

```text
“若压测通过，周一上线；压测仍在排队。”能把周一列为确定上线日吗？
```

## 参考答案

```text
不能，取决于压测
```

**常见误答**

```text
可以，已排定
```

把前提和结果分别存为条件和计划。队列状态没有提供通过证据，确定日期字段应保持为空。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：多份通知冲突时怎么回答](case-conflict-source.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-conditional&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
