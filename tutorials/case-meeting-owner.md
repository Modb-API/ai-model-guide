[自测题库](practice.md) / 信息提取与证据定位

# 从会议纪要提取负责人

## 题目

```text
阿宁提议改版，小南负责周五交付，阿宁验收。谁负责交付？
```

## 参考答案

```text
小南
```

**常见误答**

```text
阿宁
```

把提议、执行和验收拆成三个动作。交付只和“小南负责”相连，发言次数不能作为归属依据。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：客服摘要如何区分申请和到账](case-refund-status.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-meeting-owner&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
