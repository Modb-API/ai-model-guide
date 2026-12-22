[返回模型指南](../README.md)

# 排行榜同分时怎样保证翻页顺序稳定？

输入顺序每天变化时，稳定排序也可能让同分条目换页。给排序增加可复核的第二条件。

## 练习材料

```text
记录 (编号,分数)：(c,9)、(a,9)、(b,10)。每页 2 条。
```

## 准备样本

写下规则：分数降序，出现同分时按唯一编号升序。用原序和逆序两份数据分别取第一页。

## 执行对照

请模型给 Python 排序键，核查是否只对分数取负，例如 lambda row: (-row[1], row[0])。

## 判读结果

两次第一页都应是 b、a，第二页是 c。若得到 b、c，检查是否把整个二元组一起反转了。

[claude-opus-4-8](../models/claude-opus-4-8.md) · [gpt-6.2-astra](../models/gpt-6.2-astra.md) · [claude-opus-5-6](../models/claude-opus-5-6.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-sort&utm_term=tutorial)
