[自测题库](practice.md) / 向量检索与 RAG

# 余弦相似度如何处理长度

## 题目

```text
查询 (1,0)，候选 A=(4,3)、B=(1,0)。按余弦相似度谁更近？
```

## 参考答案

```text
B
```

**常见误答**

```text
A
```

A 的余弦为 4/5，B 为 1。未归一化点积会偏向较长的 A。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：零向量的余弦值能算吗](case-vec-zero.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vec-cos&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
