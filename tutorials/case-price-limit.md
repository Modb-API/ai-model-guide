[自测题库](practice.md) / 费用估算与模型对比

# 固定预算能完成多少整次请求

## 题目

```text
预算 10 元，每次固定 0.32 元，不允许超支。最多调用几次？
```

## 参考答案

```text
31 次
```

**常见误答**

```text
32 次
```

31 次是 9.92 元，32 次是 10.24 元。可完成数量向下取整，不能四舍五入到超支。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：阶梯计价怎样分段](case-price-tier.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-limit&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
