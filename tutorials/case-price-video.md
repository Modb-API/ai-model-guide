[自测题库](practice.md) / 费用估算与模型对比

# 视频按秒计费怎么处理废片

## 题目

```text
每秒 0.2 元，生成三条各 5 秒，仅选一条。三次都收费，交付这条的成本？
```

## 参考答案

```text
3 元
```

**常见误答**

```text
1 元
```

计费时长为 15 秒。1 元只覆盖最后选中的一条，不能反映筛选所需的另外两条。

## 如何复测

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

[下一题：包月和按量何时持平](case-price-flat.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-price-video&utm_term=case-md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
