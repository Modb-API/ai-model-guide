[自测题库](practice.md) / 信息提取与证据定位

# 中文否定句里的商品数量

## 题目

```text
不要两盒装，改成三包独立装，赠品照旧。提取最终购买数量和单位。
```

## 参考答案

```text
3 包
```

**常见误答**

```text
2 盒
```

先删除被否定的旧规格，再以“改成”之后的数量为准。赠品没有明示数量，不并入购买数。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：区分作者结论和受访者观点](case-quote-scope.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-negated-order&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
