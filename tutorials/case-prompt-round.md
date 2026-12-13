[自测题库](practice.md) / 提示词约束与交付格式

# 小数显示必须保留末尾零吗

## 题目

```text
把 0.5 格式化成恰好两位小数的百分数，只输出结果。
```

## 参考答案

```text
50.00%
```

**常见误答**

```text
50%
```

先乘 100 得数值 50，再按固定两位格式化并附加百分号。数值相等不代表交付格式一致。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：原文摘录可以替换同义词吗](case-prompt-verbatim.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-round&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
