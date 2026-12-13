# 模型运行观察：24 小时成功率、延迟与参考成本

采集时间 2026-12-13T20:05:18+08:00。按采集前 24 小时的公开流量汇总，包含 24 个模型标识。

各模型的负载、任务、路由和输出长度不同。成功率表示请求成功，不衡量答案质量。接口未披露样本量，不据此排名。TPS 为输出 Token 数除以生成秒数；无有效生成时长时可为零。

每千次参考预算（美元）＝2 × 每百万输入价 ＋ 0.5 × 每百万输出价。每次假设 2000 输入、500 输出，不含缓存与分组折扣。费用为按采集时参考价估算，并非账单。缺少双向参考价时用 — 表示。

| 模型 | 成功率 | 平均延迟 ms | TPS | 每千次 USD |
|---|---:|---:|---:|---:|
| gpt-6.3-astra | 99.69% | 14865 | 28.28 | 36.00 |
| gpt-6.2-sol | 98.26% | 12245 | 33.09 | 9.00 |
| gpt-6.1-sol | 99.89% | 16762 | 33.4 | — |
| gpt-6.2-astra | 99.93% | 13189 | 29.81 | 36.00 |
| gpt-6-astra | 99.94% | 12243 | 28.63 | 45.00 |
| gpt-5.6-sol | 99.88% | 15951 | 33.45 | — |
| gpt-6-sol | 99.98% | 9306 | 35.45 | — |
| codex-auto-review | 99.96% | 7016 | 37.67 | — |
| grok-4.7 | 97.97% | 18124 | 68.05 | — |
| gpt-image-2.6 | 99.41% | 34879 | 26 | — |
| grok-4.5 | 95.55% | 11137 | 89.44 | — |
| grok-4.6 | 93.8% | 12155 | 63.06 | — |
| gemini-4-hydrogen | 95.24% | 31971 | 157.72 | — |
| gemini-4-neon-low | 37.5% | 1897 | 54.13 | — |
| gemini-4-hydrogen-low | 37.5% | 1001 | 106.58 | — |
| gemini-4-neon | 100% | 41046 | 36.9 | — |
| grok-imagine-image | 100% | 11064 | 0 | — |
| gemini-4-carbon | 85.71% | 26842 | 32.21 | — |
| gemini-4-carbon-low | 50% | 1797 | 4.69 | 18.00 |
| claude-haiku-4-5 | 100% | 5805 | 78.78 | — |
| claude-fable-5 | 100% | 24355 | 189.6 | — |
| gemini-4-hydrogen-medium | 0% | 267 | 0 | — |
| gemini-4-neon-medium | 0% | 293 | 0 | — |
| gemini-4-argon | 0% | 433 | 0 | — |

[观测快照](https://guide.modbapi.com/observations.json)

[滚动汇总](https://api.modbapi.com/api/perf-metrics/summary?hours=24)

[价格目录](https://api.modbapi.com/api/pricing)

[ModbAPI](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=observations&utm_term=report)
