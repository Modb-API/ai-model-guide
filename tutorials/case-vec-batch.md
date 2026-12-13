[自测题库](practice.md) / 向量检索与 RAG

# 最后一批嵌入请求有多少条

## 题目

```text
130 个文本，每批最多 32 个，按顺序尽量装满。需几批，最后一批多少条？
```

## 参考答案

```text
5 批，2 条
```

**常见误答**

```text
4 批，2 条
```

四批只能处理 128 条，余下两条仍要单独提交。核对所有批次之和为 130。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：余弦相似度如何处理长度](case-vec-cos.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vec-batch&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
