[返回模型指南](../README.md)

# 知识库新旧手册冲突，按哪天的规则回答？

上传顺序和生效顺序可能相反。为每段材料补上适用区间，测试跨版本查询。

## 练习材料

```text
A：5 月 1 日起借期 14 天，6 月 1 日失效。
B：6 月 1 日起借期 21 天。A 最后上传。
```

## 准备样本

同一年内，以生效日包含、失效日不包含为规则。分别创建 5 月 31 日和 6 月 1 日借出的查询。

## 执行对照

先按借出日过滤文档，再要求模型回答天数并标注版本。交换上传顺序重新检索，保存命中编号。

## 判读结果

两次查询分别命中 A 的 14 天、B 的 21 天。若两个版本都入选，检查失效日比较是否误用了小于等于。

[gemini-4-carbon](../models/gemini-4-carbon.md) · [claude-opus-5](../models/claude-opus-5.md)

## 配套工具

- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=rag-version&utm_term=tutorial)
