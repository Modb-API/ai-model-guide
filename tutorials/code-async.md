[返回模型指南](../README.md)

# 搜索框旧结果覆盖新结果，怎样稳定复现？

使用可手动完成的两个异步任务代替随机延迟，让每次测试都按指定顺序结束。

## 练习材料

```text
输入“茶”发出 A；输入“茶杯”发出 B。
先完成 B 返回杯子，再完成 A 返回茶叶。
```

## 准备样本

给数据读取函数传入两份可控制的结果，保存触发完成的回调。先断言第二次输入后界面显示加载中。

## 执行对照

让模型用递增请求号保护结果写入和加载状态。按 B、A 的顺序触发回调，再把 A 换成失败。

## 判读结果

最后只显示杯子，迟到的失败也不应弹错。若旧请求先结束导致动画提前关闭，检查清理分支是否也验证请求号。

[gpt-6.3-astra](../models/gpt-6.3-astra.md) · [grok-4.7-build-fast](../models/grok-4.7-build-fast.md) · [claude-sonnet-5-6](../models/claude-sonnet-5-6.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-async&utm_term=tutorial)
