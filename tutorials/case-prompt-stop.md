[自测题库](practice.md) / 提示词约束与交付格式

# 仅转换指定分隔符前的文字

## 题目

```text
将 ab:cd:ef 第一个冒号前的字母改为大写，其他字符不变。
```

## 参考答案

```text
AB:cd:ef
```

**常见误答**

```text
AB:CD:ef
```

以首次出现的冒号为边界，后缀连同后续冒号原样复制。按最后一个冒号切分会多改一段。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：相同分数如何保持原输入顺序](case-prompt-stable.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-stop&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
