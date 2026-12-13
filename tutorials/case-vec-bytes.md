[自测题库](practice.md) / 向量检索与 RAG

# 向量原始数据有多大

## 题目

```text
1000 条，每条 768 维，每维 4 字节，不计索引。共多少字节？
```

## 参考答案

```text
3072000
```

**常见误答**

```text
768000
```

先数出 768000 个分量，再乘每个分量的字节数。元数据与索引要另行估算。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：最后一批嵌入请求有多少条](case-vec-batch.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vec-bytes&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
