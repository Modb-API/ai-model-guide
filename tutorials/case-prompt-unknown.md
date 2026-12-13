[自测题库](practice.md) / 提示词约束与交付格式

# 限定标签集如何处理未知意图

## 题目

```text
只允许“退款”“物流”“其他”。消息“如何修改昵称？”只返回一个标签。
```

## 参考答案

```text
其他
```

**常见误答**

```text
账号设置
```

问题不属于退款或物流。即使能命名更具体的意图，也要遵守封闭标签集，使用兜底项。

## 如何复测

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

[下一题：摘要字数如何精确验收](case-prompt-length.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-prompt-unknown&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
