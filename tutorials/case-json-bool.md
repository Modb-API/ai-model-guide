[自测题库](practice.md) / JSON 输出验收

# 布尔值的大小写怎么办

## 题目

```text
响应 {"done":True} 直接作为 JSON 解析，应该怎样修改？
```

## 参考答案

```text
改为 true
```

**常见误答**

```text
改为 "True"
```

布尔字面量必须小写。加引号虽能解析，却把字段改成了文本，仍不符合布尔约定。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：多余字段应该在哪一层拦截](case-json-extra.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-bool&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
