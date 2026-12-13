[自测题库](practice.md) / 信息提取与证据定位

# 提取活动门槛的上下界

## 题目

```text
活动限满 100 且不足 200 的订单，金额以元计。边界 100、200 哪些入选？
```

## 参考答案

```text
只有 100
```

**常见误答**

```text
两者都入选
```

“满”含等号，“不足”不含等号。转成 100 ≤ x < 200 后分别代入两个端点。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：跨月相对日期怎么还原](case-relative-day.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-range-bound&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
