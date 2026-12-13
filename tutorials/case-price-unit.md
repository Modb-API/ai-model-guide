[自测题库](practice.md) / 费用估算与模型对比

# 每千和每百万怎样比较

## 题目

```text
A 每千 0.003 元，B 每百万 4 元。相同输入量下哪个更低？
```

## 参考答案

```text
A，每百万 3 元
```

**常见误答**

```text
B，每百万 4 元
```

一百万含一千个千，A 的单价乘 1000 后为 3。同单位比较才有意义。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：每百万 Token 的单次费用](case-price-million.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-unit&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
