[自测题库](practice.md) / 费用估算与模型对比

# 每百万 Token 的单次费用

## 题目

```text
输入 2000、输出 500，单价分别为每百万 2 元和 8 元。单次合计？
```

## 参考答案

```text
0.008 元
```

**常见误答**

```text
0.02 元
```

输入费用 0.004，输出费用也是 0.004。把全部用量按较贵的输出价格计算会明显高估。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：缓存命中和未命中如何分账](case-price-cache.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-million&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
