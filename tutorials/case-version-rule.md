[自测题库](practice.md) / 信息提取与证据定位

# 从多版说明中选择生效条款

## 题目

```text
旧规不限次数，新规自 6 月 1 日起每天三次。5 月 31 日提交的请求适用哪条？
```

## 参考答案

```text
不限次数
```

**常见误答**

```text
每天三次
```

先把请求日放到规则生效区间内。新规虽在文本中更靠后，却不能追溯应用到前一天。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：表单缺失值和地名猜测](case-missing-city.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-version-rule&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
