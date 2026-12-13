[返回模型指南](../README.md)

# 分页读取为什么漏掉不足一页的结果？

最后一批数据和结束标记可能同时到达。用模拟接口确认循环先消费数据再决定退出。

## 练习材料

```text
第 1 页：items=[1,2]，next=p2
第 2 页：items=[3]，next=null
```

## 准备样本

准备按游标查表的替身，记录每个游标被读取的次数。让代码助手为输出列表和调用轨迹各写一个断言。

## 执行对照

先演示遇到空 next 就退出，再把追加 items 移到判断之前。增加首批为空但带 p2 的变体。

## 判读结果

首轮完整结果是 1、2、3；变体仍应读到 3。若游标反复返回 p2，报告分页异常并停止，不重复消费同一页。

[claude-sonnet-5-5](../models/claude-sonnet-5-5.md) · [kimi-k2.7-code-highspeed](../models/kimi-k2.7-code-highspeed.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-page&utm_term=tutorial)
