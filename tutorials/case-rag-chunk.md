[自测题库](practice.md) / 向量检索与 RAG

# 重叠切块怎样保留文末

## 题目

```text
文档长 950，块长 400、重叠 100，从位置 0 开始。最后一个必要块从哪里开始？
```

## 参考答案

```text
600
```

**常见误答**

```text
900
```

步长 300，起点 0、300、600 已覆盖到文末。900 开始的短块没有新增内容。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：引用的段落支持结论吗](case-rag-cite.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rag-chunk&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
