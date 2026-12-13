[自测题库](practice.md) / JSON 输出验收

# 长整数 ID 的精度丢失

## 题目

```text
编号 9007199254740993 要经过 JavaScript 普通 JSON.parse 并保持每一位。应如何编码？
```

## 参考答案

```text
用十进制字符串
```

**常见误答**

```text
用 Number
```

该整数不能被双精度数精确表示。上游加引号，再与原串逐字符比对，丢位之后转字符串无法恢复。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：重复键能否作为多值字段](case-json-repeat.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-precision&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
