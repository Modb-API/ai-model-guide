[自测题库](practice.md) / 提示词约束与交付格式

# 分类输出如何保持输入顺序

## 题目

```text
对 B:好、A:差、C:好 依次标注正或负，只返回英文逗号分隔的标签。
```

## 参考答案

```text
正,负,正
```

**常见误答**

```text
负,正,正
```

按输入位置逐项映射，不按 ID 排序。对照首项 B，可以立即发现按字母重排的错误。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：去重时怎样保留首次出现的写法](case-prompt-dedupe.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-order&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
