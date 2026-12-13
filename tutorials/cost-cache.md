[返回模型指南](../README.md)

# 缓存命中折扣怎样避免重复计算输入量？

先弄清总输入是否已包含命中部分。用一组虚构单价分别核算命中和普通输入。

## 练习材料

```text
练习：总输入 10000，其中命中 6000，输出 1000。每千单位普通 2、命中 0.5、输出 4 元。
```

## 准备样本

画出三栏用量。普通输入等于总输入减去已包含的命中量，先验证两栏相加等于总输入。

## 执行对照

逐项计算 4×2、6×0.5、1×4，再用全部未命中的情形作为对照。用相同单位记录差额。

## 判读结果

合计 15 元，未命中为 24 元，节省 9 元。若得到 27 元，查是否多算了 6000 普通输入；真实账单先核对字段口径。

[gpt-6.1-sol](../models/gpt-6.1-sol.md) · [claude-sonnet-5](../models/claude-sonnet-5.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=cost-cache&utm_term=tutorial)
