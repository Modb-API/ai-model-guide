[返回模型指南](../README.md)

# 模型升级前怎样定位被平均分掩盖的退步？

总分相同也可能换了一批失败样本。用固定题号找出需要人工复核的变化。

## 练习材料

```text
题号 A、B、C、D、E。
旧版通过 A、B、C、D；新版通过 A、C、D、E。
```

## 准备样本

冻结输入、判定规则和参考答案，按题号连接两份结果。分别标记持续通过、新增通过、由对变错、持续失败。

## 执行对照

先算通过率，再取旧版通过集合减新版通过集合。把退步题与改善题并排，检查业务重要程度。

## 判读结果

两版都是 80%，B 退步、E 改善。若 B 是必须通过的字段校验，单独复现 B 后再决定是否切换。

[claude-opus-4-6](../models/claude-opus-4-6.md) · [claude-opus-4-7](../models/claude-opus-4-7.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=eval-drift&utm_term=tutorial)
