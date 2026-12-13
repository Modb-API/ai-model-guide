[自测题库](practice.md) / 费用估算与模型对比

# 缓存命中和未命中如何分账

## 题目

```text
共输入 10000，其中 6000 命中。命中每千 0.1 元，未命中每千 0.5 元。输入费？
```

## 参考答案

```text
2.6 元
```

**常见误答**

```text
5.6 元
```

命中部分 0.6，未命中部分 4 × 0.5 = 2。两部分互斥，不能再对总量收一次全价。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：每个成功任务实际花费](case-price-success.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-cache&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
