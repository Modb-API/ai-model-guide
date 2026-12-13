[自测题库](practice.md) / 代码审查与最小反例

# 循环里创建的函数读到哪个值

## 题目

```text
Python 执行 fs=[lambda: i for i in range(3)]。循环结束后 fs[0]() 返回什么？
```

## 参考答案

```text
2
```

**常见误答**

```text
0
```

闭包读取同一个已经走到末尾的变量。用 lambda i=i: i 在每次定义时绑定对应值。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：配置字符串 false 为什么为真](case-py-truth.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-py-closure&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
