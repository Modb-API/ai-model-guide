[自测题库](practice.md) / JSON 输出验收

# 如何区分字段缺失和显式 null

## 题目

```text
要求 comment 必须出现，值允许为空。{} 和 {"comment":null} 哪个合格？
```

## 参考答案

```text
仅第二个
```

**常见误答**

```text
都合格
```

先判断键是否存在，再判断值。只读取并用 null 兜底会抹掉键缺失这一状态。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：长整数 ID 的精度丢失](case-json-precision.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-null&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
