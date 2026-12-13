[自测题库](practice.md) / 费用估算与模型对比

# 阶梯计价怎样分段

## 题目

```text
前 1000 次每次 0.1 元，超出部分 0.06 元。总计 1200 次，费用多少？
```

## 参考答案

```text
112 元
```

**常见误答**

```text
72 元
```

第一档 100 元，第二档仅 200 次即 12 元。题设是超出部分优惠，不是整单改价。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：按次舍入与汇总舍入的差异](case-price-round.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-tier&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
