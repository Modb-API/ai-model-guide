[返回模型指南](../README.md)

# 百分比分摊后总和为 99，怎样补齐最后一格？

整数百分比用于展示时需要明确余量分给谁。让模型实现一条可重复的平局规则。

## 练习材料

```text
A、B、C 各 1 票；展示位合计 100。
平局按字母升序，原始票数不可修改。
```

## 准备样本

先用整数除法计算各项下界和余数，记录下界之和。剩余格数等于 100 减这个和。

## 执行对照

按余数从大到小、编号从小到大依次补一格。将输入倒序后重跑，再测全为零票。

## 判读结果

三项为 34、33、33，A 始终获得余量。零票样本应标为暂无数据；若出现除零，先处理总数为空的分支。

[glm-5.2](../models/glm-5.2.md) · [grok-4.7-build-fast](../models/grok-4.7-build-fast.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-round&utm_term=tutorial)
