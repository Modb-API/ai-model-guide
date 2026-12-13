[自测题库](practice.md) / JSON 输出验收

# 多余字段应该在哪一层拦截

## 题目

```text
仅允许 name 字段。收到 {"name":"林","age":20}，应报告什么？
```

## 参考答案

```text
额外字段 age
```

**常见误答**

```text
JSON 语法错误
```

对象可正常解析。比较实际键集合与允许集合的差集，指出 age，别把未知字段误报成缺少 name。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：如何区分字段缺失和显式 null](case-json-null.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-extra&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
