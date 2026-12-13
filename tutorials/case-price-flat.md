[自测题库](practice.md) / 费用估算与模型对比

# 包月和按量何时持平

## 题目

```text
月费 60 元不限次，按量每次 0.15 元。多少次费用相等？
```

## 参考答案

```text
400 次
```

**常见误答**

```text
401 次
```

令 0.15 × 次数 = 60。第 401 次才是包月严格更便宜，题目问的是相等点。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：历史价格变动百分比](case-price-history.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-flat&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
