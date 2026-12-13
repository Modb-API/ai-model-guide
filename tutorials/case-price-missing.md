[自测题库](practice.md) / 费用估算与模型对比

# 缺失输出价能否直接排名

## 题目

```text
A 只有输入价 1，B 输入价 2、输出价 3。输入输出都非零，能否确定 A 总价更低？
```

## 参考答案

```text
不能确定
```

**常见误答**

```text
A 一定更低
```

A 输出价未知，可能抵消输入优势。应标注不可比，补齐同单位输出价再计算。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：混合路由的平均费用](case-price-mix.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-missing&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
