[自测题库](practice.md) / 信息提取与证据定位

# 表单缺失值和地名猜测

## 题目

```text
“联系人：上海组小林；收件地：待定”。提取收件城市，缺失用 null。
```

## 参考答案

```text
null
```

**常见误答**

```text
上海
```

团队名属于联系人字段。只从收件地址取值，不能把附近出现的地名填进空字段。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：中文否定句里的商品数量](case-negated-order.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-missing-city&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
