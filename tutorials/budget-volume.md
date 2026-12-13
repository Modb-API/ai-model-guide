[返回模型指南](../README.md)

# 调用量有高峰时，怎样估算月度用量？

拿普通日乘整月会漏掉活动流量。先把日期按互斥场景分桶，再计算输入与输出总量。

## 练习材料

```text
练习月 30 天：普通日 26 天每天 500 次，活动日 4 天每天 2000 次。每次输入 800、输出 200 单位。
```

## 准备样本

先核对两类天数之和，活动日替代普通日。把每日请求量乘天数后合计，不要重复加一遍基础流量。

## 执行对照

按总次数分别乘输入和输出均值，再把活动日次数提高 25% 重算，其他条件保持不变。

## 判读结果

基准 21000 次，输入 1680 万、输出 420 万。上调后 23000 次，若得到 25000 次，检查活动日是否又算了普通日。

[gemini-3.8-flash](../models/gemini-3.8-flash.md) · [claude-haiku-4-5](../models/claude-haiku-4-5.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=budget-volume&utm_term=tutorial)
