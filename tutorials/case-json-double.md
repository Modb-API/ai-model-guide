[自测题库](practice.md) / JSON 输出验收

# 双重编码的对象怎样识别

## 题目

```text
解析 "{\"id\":3}" 一次，得到字符串还是对象？
```

## 参考答案

```text
字符串
```

**常见误答**

```text
对象
```

最外层是引号。检查解析后类型并定位重复序列化的环节，不要对所有字符串递归解析。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：空数组能满足至少一项吗](case-json-empty.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-double&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
