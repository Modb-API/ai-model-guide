[自测题库](practice.md) / 费用估算与模型对比

# 按次舍入与汇总舍入的差异

## 题目

```text
单次 0.004 元，共 1000 次，只在汇总后保留两位小数。合计？
```

## 参考答案

```text
4.00 元
```

**常见误答**

```text
0.00 元
```

先用完整精度相乘，最终才格式化。逐次舍入到分会把所有小额调用都抹成零。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：视频按秒计费怎么处理废片](case-price-video.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-round&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
