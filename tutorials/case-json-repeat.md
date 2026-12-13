[自测题库](practice.md) / JSON 输出验收

# 重复键能否作为多值字段

## 题目

```text
{"tag":"红","tag":"蓝"} 要跨解析器保留两个标签，怎样改写？
```

## 参考答案

```text
{"tag":["红","蓝"]}
```

**常见误答**

```text
保留重复键
```

部分解析器只留下最后一个值。数组明确保留两个标签及其顺序，读回时检查长度为二。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：逐行 JSON 和单个文档](case-json-lines.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-repeat&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
