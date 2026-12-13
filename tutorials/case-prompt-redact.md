[自测题库](practice.md) / 提示词约束与交付格式

# 文本脱敏如何保留其他数字

## 题目

```text
将“工单42，编号867530”中的六位编号只显示末两位，前四位用星号替换，其他不变。
```

## 参考答案

```text
工单42，编号****30
```

**常见误答**

```text
工单**，编号****30
```

先定位编号字段，再遮盖前四位。工单号不属于变换范围，应逐字保留。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：术语表如何处理长短词冲突](case-prompt-glossary.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-redact&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
