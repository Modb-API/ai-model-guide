[自测题库](practice.md) / JSON 输出验收

# 枚举值的大小写能否忽略

## 题目

```text
状态仅允许 open、closed。返回 {"state":"Open"}，严格校验结果是什么？
```

## 参考答案

```text
枚举不匹配
```

**常见误答**

```text
通过
```

字符串类型正确，但大写 O 不在精确列表中。若允许归一化，应先记录原值再按明确规则转换。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：代码围栏会让 JSON 解析失败吗](case-json-fence.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-enum&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
