[自测题库](practice.md) / 向量检索与 RAG

# 检索前五条的精确率

## 题目

```text
前五项相关性为 对、错、对、错、错，库中相关项共 8 个。Precision@5？
```

## 参考答案

```text
40%
```

**常见误答**

```text
25%
```

命中两项，分母是返回的五项。除以全部八项计算的是召回率。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：检索漏掉多少相关文档](case-rag-recall.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rag-precision&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
