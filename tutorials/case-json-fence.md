[自测题库](practice.md) / JSON 输出验收

# 代码围栏会让 JSON 解析失败吗

## 题目

```text
响应由 三个反引号加 json、换行、{"ok":true}、换行和三个反引号组成。整段能直接解析吗？
```

## 参考答案

```text
不能
```

**常见误答**

```text
能，内部是对象
```

首个非空白字符是反引号。要求模型只输出对象，或仅在两端围栏完整匹配时提取内部文本再解析。

## 如何复测

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

[下一题：JSON 数组的尾逗号](case-json-trailing.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-json-fence&utm_term=case-md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
