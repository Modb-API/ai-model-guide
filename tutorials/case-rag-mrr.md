[自测题库](practice.md) / 向量检索与 RAG

# 首条命中的倒数排名

## 题目

```text
两次查询的首个相关结果分别在第 1 和第 4 位。MRR 是多少？
```

## 参考答案

```text
0.625
```

**常见误答**

```text
0.4
```

先求每次排名倒数，再平均 (1 + 0.25)/2。先平均排名再取倒数会得出另一个统计量。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：多个片段如何按来源去重](case-rag-parent.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rag-mrr&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
