[返回模型指南](../README.md)

# 排班冲突检测：首尾相接算不算重叠？

让代码助手先写出时间边界约定，再实现判断。用相接、包含和反向输入检查逻辑。

## 练习材料

```text
甲 09:00–10:00；乙 10:00–11:00；丙 09:15–09:45。
```

## 准备样本

在同一天内用分钟数表示时间，开始包含、结束不包含。先拒绝开始不早于结束的区间。

## 执行对照

把两个开始时刻的较大值与两个结束时刻的较小值比较。调换甲乙顺序，再让丙完整落在甲内。

## 判读结果

甲乙不冲突，甲丙冲突，交换参数结果不变。若包含场景失败，检查是否只检测了一个区间的端点。

[minimax-m4](../models/minimax-m4.md) · [claude-sonnet-4-6](../models/claude-sonnet-4-6.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-interval&utm_term=tutorial)
