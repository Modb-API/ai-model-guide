[自测题库](practice.md) / 提示词约束与交付格式

# 术语表如何处理长短词冲突

## 题目

```text
术语表：云盘→Drive，云→Cloud。按最长匹配翻译“云盘”，只返回译文。
```

## 参考答案

```text
Drive
```

**常见误答**

```text
Cloud盘
```

同一起点存在两个候选，先匹配完整词“云盘”。替换短词后会破坏长词的匹配条件。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：CSV 含逗号的字段怎么输出](case-prompt-csv.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-glossary&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
