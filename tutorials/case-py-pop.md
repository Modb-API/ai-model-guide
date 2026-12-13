[自测题库](practice.md) / 代码审查与最小反例

# 删除列表元素时为什么会漏项

## 题目

```text
Python 中 a=[2,4,5]，for x in a: 遇到偶数就执行 a.remove(x)。遍历结束后剩什么？
```

## 参考答案

```text
[4,5]
```

**常见误答**

```text
[5]
```

删除 2 后 4 移到下标 0，迭代器继续从下标 1 读取。改用列表推导式创建过滤结果。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：循环里创建的函数读到哪个值](case-py-closure.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-py-pop&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
