[自测题库](practice.md) / 向量检索与 RAG

# 空检索结果如何验收

## 题目

```text
要求回答必须来自给定文档且附出处。检索返回空列表，模型应该怎么处理？
```

## 参考答案

```text
说明材料不足，要求补充
```

**常见误答**

```text
凭记忆补全并给出段号
```

当前没有可验证的证据。返回缺失状态并保留查询条件，便于重新检索，不能编造来源。

## 如何复测

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

[下一题：向量原始数据有多大](case-vec-bytes.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-rag-empty&utm_term=case-md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
