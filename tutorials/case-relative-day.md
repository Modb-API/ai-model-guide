[自测题库](practice.md) / 信息提取与证据定位

# 跨月相对日期怎么还原

## 题目

```text
基准日是 2024-02-28，消息写“后天发货”。输出公历日期。
```

## 参考答案

```text
2024-03-01
```

**常见误答**

```text
2024-03-02
```

2024 年有 2 月 29 日。先前进一天到闰日，再前进一天进入三月，避免固定按 28 天处理。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：保留产品编号中的前导零](case-part-number.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-relative-day&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
