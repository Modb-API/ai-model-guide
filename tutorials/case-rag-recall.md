[自测题库](practice.md) / 向量检索与 RAG

# 检索漏掉多少相关文档

## 题目

```text
标准相关集 A、B、C、D，返回 C、X、A。召回率是多少？
```

## 参考答案

```text
50%
```

**常见误答**

```text
约 66.7%
```

交集为 A、C，标准集共四项。漏掉 B、D，因此召回一半。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：首条命中的倒数排名](case-rag-mrr.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rag-recall&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
