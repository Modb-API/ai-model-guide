[返回模型指南](../README.md)

# 十次请求如何手算 P50 和 P95？

分位数工具可能采用不同插值方式。先约定最近秩算法，再用小样本核对看板。

[English](en-latency-percentile.md)

## 练习材料

```text
耗时毫秒：90、120、100、110、150、140、160、130、170、900。
```

## 准备样本

将数据升序排列，标上从 1 开始的序号。本练习使用样本数乘分位比例后向上取整的位置。

## 执行对照

P50 取第 5 项，P95 取第 10 项。把最慢的一次从 900 改成 180，重新计算两个指标。

## 判读结果

前后 P50 均为 130，P95 从 900 变成 180。小样本中这个口径的 P95 恰是最大值，先扩大样本再做长期判断。

[gemini-4-neon-low](../models/gemini-4-neon-low.md) · [kimi-k3.1-pro-highspeed](../models/kimi-k3.1-pro-highspeed.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://kit.modbapi.com/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=latency-percentile&utm_term=tutorial)
