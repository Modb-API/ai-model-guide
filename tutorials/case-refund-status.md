[自测题库](practice.md) / 信息提取与证据定位

# 客服摘要如何区分申请和到账

## 题目

```text
周一提交退款，周二审核通过，预计周五入账。截至周三能确认什么？
```

## 参考答案

```text
审核通过，到账未确认
```

**常见误答**

```text
已到账
```

“预计”描述计划。记录最新已发生事件和下一节点两个字段，只有交易回执才能把后者转为已完成。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：从多版说明中选择生效条款](case-version-rule.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-refund-status&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
