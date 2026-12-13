[返回模型指南](../README.md)

# 门店名单去重：怎样避免把同名分店合并？

相似店名只能提供候选。用地址和分店号确认实体，并让每次合并都能回到原始记录。

## 练习材料

```text
a 青禾·东店，湖路8号，D01
b 青禾东店，湖路 8 号，D01
c 青禾东店，湖路18号，D02
```

## 准备样本

保留原始行号，另建规范列，只去空格和间隔点。要求模型先按规范店名找候选，不立即删除任何行。

## 执行对照

比对门牌号和非空店号；让模型输出分组、依据和冲突。再清空 c 的店号，检查是否仍保留地址差异。

## 判读结果

输出两组 {a,b} 与 {c}。缺少店号时 c 仍需单独复核。若 18 被当成 8，改为提取完整门牌号后做相等比较。

[kimi-k3.1-pro-highspeed](../models/kimi-k3.1-pro-highspeed.md) · [grok-4.5](../models/grok-4.5.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=entity-dedup&utm_term=tutorial)
