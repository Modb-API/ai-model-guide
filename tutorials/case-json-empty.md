[自测题库](practice.md) / JSON 输出验收

# 空数组能满足至少一项吗

## 题目

```text
约定 items 必须是至少含一项的数组。{"items":[]} 能通过语法和业务两层吗？
```

## 参考答案

```text
语法通过，业务失败
```

**常见误答**

```text
两层都通过
```

数组存在且类型正确，但长度为零。将最小长度与字段必填分开报告，便于定位缺失内容。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：字符串分数和数值分数](case-json-numeric.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-empty&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
