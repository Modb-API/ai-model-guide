[自测题库](practice.md) / 代码审查与最小反例

# parseInt 用作 map 回调的陷阱

## 题目

```text
JavaScript 对 ['1','2','3'].map(parseInt) 求值，第二项是什么？
```

## 参考答案

```text
NaN
```

**常见误答**

```text
2
```

map 把索引 1 作为第二个参数传入，基数 1 无效。改用 s => parseInt(s,10) 明确进制。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：对象展开能否隔离嵌套修改](case-js-copy.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-js-map&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
