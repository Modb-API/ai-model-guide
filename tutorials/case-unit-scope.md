[自测题库](practice.md) / 信息提取与证据定位

# 从报价单识别收费单位

## 题目

```text
“支持费 30 元／账号／月，培训费 50 元／场。”哪个字段依赖账号数？
```

## 参考答案

```text
支持费
```

**常见误答**

```text
培训费
```

将斜线后的单位拆成计费维度。培训按场计，账号数变化不会直接改变场次。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：从会议纪要提取负责人](case-meeting-owner.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-unit-scope&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
