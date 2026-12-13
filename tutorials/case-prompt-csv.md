[自测题库](practice.md) / 提示词约束与交付格式

# CSV 含逗号的字段怎么输出

## 题目

```text
输出一行逗号分隔的 CSV，两列分别为 Lee, Jo 和 7。仅必要时加双引号。
```

## 参考答案

```text
"Lee, Jo",7
```

**常见误答**

```text
Lee, Jo,7
```

第一列内含分隔符，必须整体加引号。使用 CSV 解析器回读应正好得到两列。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：拆分清单时如何处理括号](case-prompt-split.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-csv&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
