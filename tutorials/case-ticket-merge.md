[自测题库](practice.md) / 信息提取与证据定位

# 多轮工单如何保留更正值

## 题目

```text
首条：订单 B71，型号 S。追问后回复：订单号写反了，是 B17，型号没错。给出最终记录。
```

## 参考答案

```text
B17 / S
```

**常见误答**

```text
B71 / S
```

更正作用于订单号这一个字段。将修改当作局部覆盖，保留没有被更正的型号。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：提取活动门槛的上下界](case-range-bound.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ticket-merge&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
