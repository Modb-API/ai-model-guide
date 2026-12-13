[自测题库](practice.md) / 信息提取与证据定位

# 多份通知冲突时怎么回答

## 题目

```text
同一会议，两份无时间戳、同等权威的通知分别写 301 和 302。只根据材料给出地点。
```

## 参考答案

```text
列出冲突，待核对
```

**常见误答**

```text
以末条 302 为准
```

输入顺序不等于版本顺序。并列两个房间号，向发布方索取更新时间或正式更正再合并。

## 如何复测

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

[下一题：从报价单识别收费单位](case-unit-scope.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-conflict-source&utm_term=case-md)

## 配套工具

- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
