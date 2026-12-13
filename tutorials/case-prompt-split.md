[自测题库](practice.md) / 提示词约束与交付格式

# 拆分清单时如何处理括号

## 题目

```text
把“茶（红、绿）、水”按最外层顿号拆分，用中文分号连接，保留括号内容。
```

## 参考答案

```text
茶（红、绿）；水
```

**常见误答**

```text
茶（红；绿）；水
```

扫描到左括号时进入内部，直到遇到右括号才恢复分割。最终只有两个顶层项目，使用中文分号。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：小数显示必须保留末尾零吗](case-prompt-round.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-split&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
