[自测题库](practice.md) / 提示词约束与交付格式

# 相同分数如何保持原输入顺序

## 题目

```text
输入 C=8、B=9、A=8。按分数降序，同分保留先后，输出连续字母。
```

## 参考答案

```text
BCA
```

**常见误答**

```text
BAC
```

B 排第一。C 和 A 同分，C 在原序列更早，不能另按字母作为第二排序键。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：限定标签集如何处理未知意图](case-prompt-unknown.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-stable&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
