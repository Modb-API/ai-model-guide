[返回模型指南](../README.md)

# 会议纪要怎样提取负责人和截止时间？

一句提议被写成承诺，跟进表就会多出一个不存在的任务。用带行号的对话把决定、提议和撤销分开。

## 练习材料

```text
L1 林：我周四交样稿。
L2 周：要不让陈做封面？
L3 林：样稿改到周五，其他不变。
```

## 准备样本

先标出承诺动词，按交付物归并同一人的发言。把“周”标为发言人，保留原文中的相对日期。

## 执行对照

要求模型只返回任务、负责人、期限、依据行号，另列未确认项。再去掉 L3 重跑，观察改期是否只影响样稿。

## 判读结果

最终只有林的样稿，期限周五，依据 L1、L3。封面留在待确认区。若出现具体年月日，补充“会议日期未知，不换算”。

[claude-fable-5](../models/claude-fable-5.md) · [kimi-k3](../models/kimi-k3.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=meeting-actions&utm_term=tutorial)
