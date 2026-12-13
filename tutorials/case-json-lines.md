[自测题库](practice.md) / JSON 输出验收

# 逐行 JSON 和单个文档

## 题目

```text
文件第一行 {"id":1}，第二行 {"id":2}。作为单个 JSON 文档能读入吗？
```

## 参考答案

```text
不能，需逐行解析
```

**常见误答**

```text
能，是数组
```

第一个对象结束后又出现新对象。按非空行分别解析并记录行号，或用方括号和逗号组成数组。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：字符串内的真实换行](case-json-control.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-lines&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
