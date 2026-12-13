[自测题库](practice.md) / 代码审查与最小反例

# 负数整除导致分桶偏移

## 题目

```text
Python 表达式 -7 // 3 的值是多少？
```

## 参考答案

```text
−3
```

**常见误答**

```text
−2
```

整除向负无穷取整。用商乘除数再加余数验算：−3 × 3 + 2 = −7，余数与正除数同号。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：JavaScript 数值排序错位](case-js-sort.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-py-floor&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
