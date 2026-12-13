[返回模型指南](../README.md)

# 把客服对话整理成可复现的缺陷报告

客服记录里常混着猜测。把环境、动作、现象和推测分栏，开发者才能按同一条路径复查。

## 练习材料

```text
客户：平板横屏，筛选蓝色，再点第二页就全是红色。是不是缓存坏了？
```

## 准备样本

准备一份至少两页的模拟色卡目录，先确认蓝色商品足够翻页。将来访原话放在报告末尾供核对。

## 执行对照

请模型输出编号步骤、实际表现、期望表现和待补信息。按步骤复现一次，再改为竖屏，记录差异而不预设结果。

## 判读结果

报告应包含“横屏→筛蓝→翻页”及期望保留蓝色筛选。系统版本未知，缓存仅是猜测；若写成根因，把它移到待验证假设。

[claude-sonnet-4-6](../models/claude-sonnet-4-6.md) · [kimi-k2.6](../models/kimi-k2.6.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=issue-form&utm_term=tutorial)
