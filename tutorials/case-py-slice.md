[自测题库](practice.md) / 代码审查与最小反例

# Python 切片的右端点

## 题目

```text
取 'ABCDE'[1:4]，结果中是否包含 E？给出字符串。
```

## 参考答案

```text
BCD
```

**常见误答**

```text
BCDE
```

位置 1 到 3 参与切片，停止位置 4 排除。若要包含末尾，可省略停止下标。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：合并字段时漏掉最后一条](case-py-zip.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-py-slice&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
