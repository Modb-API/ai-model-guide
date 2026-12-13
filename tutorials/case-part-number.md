[自测题库](practice.md) / 信息提取与证据定位

# 保留产品编号中的前导零

## 题目

```text
“SKU 00042，库存 007 件”。按字符串编号、整数库存输出二元组。
```

## 参考答案

```text
["00042",7]
```

**常见误答**

```text
[42,7]
```

编号不参与算术，去掉零可能合并两个商品；库存是计数，可以安全地转为十进制整数。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：提取有前提的发布计划](case-conditional.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-part-number&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
