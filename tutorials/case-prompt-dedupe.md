[自测题库](practice.md) / 提示词约束与交付格式

# 去重时怎样保留首次出现的写法

## 题目

```text
输入 Tea、tea、COFFEE、Tea，忽略大小写去重，保留首次拼写，使用英文逗号连接。
```

## 参考答案

```text
Tea,COFFEE
```

**常见误答**

```text
tea,coffee
```

比较时使用小写键，输出时取首次出现的原串。归一化只用于判重。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：文本脱敏如何保留其他数字](case-prompt-redact.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-dedupe&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
