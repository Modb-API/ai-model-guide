[自测题库](practice.md) / 费用估算与模型对比

# 混合路由的平均费用

## 题目

```text
每 10 次请求有 8 次走 0.1 元方案，2 次走 0.6 元方案。平均每次多少？
```

## 参考答案

```text
0.2 元
```

**常见误答**

```text
0.35 元
```

总费用 0.8 + 1.2 = 2，除以 10。直接平均两个单价等同于假定流量各占一半。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：免费额度跨日能否结转](case-price-free.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-mix&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
