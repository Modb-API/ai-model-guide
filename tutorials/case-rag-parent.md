[自测题库](practice.md) / 向量检索与 RAG

# 多个片段如何按来源去重

## 题目

```text
前四段来自 A1、A2、B1、C1，字母代表文档。要求两份不同来源，按首现顺序取哪两段？
```

## 参考答案

```text
A1、B1
```

**常见误答**

```text
A1、A2
```

用文档 ID 判断是否重复，遇到 A2 时跳过，继续读取到 B1 才满足来源数。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：重叠切块怎样保留文末](case-rag-chunk.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rag-parent&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
