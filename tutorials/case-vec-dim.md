[自测题库](practice.md) / 向量检索与 RAG

# 不同维度向量能直接点积吗

## 题目

```text
索引为 768 维，查询为 1024 维。直接截短查询是否足以保证可比？
```

## 参考答案

```text
不足以保证
```

**常见误答**

```text
截成 768 即可
```

维数对齐不代表坐标含义一致。核对两侧编码空间和版本，必要时用同一方案重建索引。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：检索前五条的精确率](case-rag-precision.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vec-dim&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
