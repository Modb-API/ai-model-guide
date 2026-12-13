[自测题库](practice.md) / 代码审查与最小反例

# 合并字段时漏掉最后一条

## 题目

```text
list(zip(['A','B'],[2])) 在 Python 中生成几个元组？
```

## 参考答案

```text
1
```

**常见误答**

```text
2
```

zip 在短序列耗尽时停止。若订单和金额必须一一对应，先检查长度，避免静默丢弃 B。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：负数整除导致分桶偏移](case-py-floor.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-py-zip&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
