# 按成功交付核算模型成本

[能力与协议表](docs/capabilities.csv) · [历史参考价](docs/prices.csv) · [公开目录](https://modbapi.com/zh/pricing)

参考价取自公开目录的 `official_input_price_usd` 和 `official_output_price_usd`，只计算两项均为正的 Token 条目。每次输入 2,000、输出 500 Token，一万次对应 20 与 5 百万 Token。示例总额（美元）= 输入单价 × 20 + 输出单价 × 5。首次记录的变化列留空。分组、阶梯、缓存和实际输出会改变账单。这是预算基线，没有进行付费模型测试。

## 记录自己的结果

固定同一组脱敏样本、并发数、超时和输出上限，交替跑不同模型。先写验收标准（例如 JSON 可解析且所有字段完全一致），再盲评。每次尝试保存一行 JSON 到本地 `observations.jsonl`，包括失败和重试。以下只说明格式，数字为演示值：

```json
{"suite":"orders-v1","model":"example","ms":350,"usd":0.001,"passed":true}
```

```sh
python3 benchmark.py < observations.jsonl > results.csv
```

从发送请求到完整交付或失败计时；视频计至完成，不以任务提交代替。`usd` 为该次实际费用。按套件和模型输出通过率、全样本耗时中位数、最近秩 P95、总费用除以通过数。没有通过样本时单位成功费用留空。小样本 P95 易波动，请连同样本数一起报告。不要提交原始响应、私人素材或密钥。
