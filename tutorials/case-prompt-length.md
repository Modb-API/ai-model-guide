[自测题库](practice.md) / 提示词约束与交付格式

# 摘要字数如何精确验收

## 题目

```text
把“今晚八点开始停水”改写为恰好六个汉字，不加标点，保留今晚、八点、停水。
```

## 参考答案

```text
今晚八点停水
```

**常见误答**

```text
今晚八点将停水
```

三个指定词各占两个汉字，已经用完六个位置。插入语气词会破坏长度约束。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：分类输出如何保持输入顺序](case-prompt-order.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-length&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
