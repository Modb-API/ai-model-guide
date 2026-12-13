[自测题库](practice.md) / 费用估算与模型对比

# 每个成功任务实际花费

## 题目

```text
100 次调用合计 45 元，90 次成功，失败费用已计入。每次成功均摊多少？
```

## 参考答案

```text
0.50 元
```

**常见误答**

```text
0.45 元
```

总支出不变，分母取可交付的 90 个结果。0.45 是每次尝试平均费用。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：固定预算能完成多少整次请求](case-price-limit.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-success&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
