[返回模型指南](../README.md)

# 一对多关联把订单数放大，怎样修正聚合？

用两张极小的表解释为什么关联后求和会重复，顺便验证金额相同的两笔记录。

[English](en-code-join.md)

## 练习材料

```text
订单：O1=30，O2=30。
明细：O1 茶、O1 杯、O2 碟。
```

## 准备样本

在纸上展开按订单号匹配的三行，分别计算行数和订单金额合计。让模型说明每一行代表什么。

## 执行对照

先将明细按订单号统计件数，再与订单逐笔关联。另加无明细的 O3=10，约定仍计入订单总额。

## 判读结果

原始两单应为 60，加 O3 后为 70。对金额去重会把前两单合成 30，应按订单号确定粒度。

[claude-opus-5-5](../models/claude-opus-5-5.md) · [kimi-k2.7-code](../models/kimi-k2.7-code.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-join&utm_term=tutorial)
