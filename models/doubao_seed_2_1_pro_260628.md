[模型指南](../README.md) / [对话与推理](../README.md#chat)

# doubao_seed_2_1_pro_260628：下划线路由核对

豆包 Seed 2.1 Pro 另有全下划线写法。不要在配置导入时自动把它转成短横线。

[在 ModbAPI 核对 doubao_seed_2_1_pro_260628 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao_seed_2_1_pro_260628&utm_term=markdown) · 历史记录

## 怎么试用？

导入含两种写法的配置，分别对同一段文字做摘要，检查日志是否能区分两次调用。

## API 接入信息

模型 ID：`doubao_seed_2_1_pro_260628`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：doubao_seed_2_1_pro_260628。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。



**相关条目**：[doubao-seed-2-1-pro-260628](doubao-seed-2-1-pro-260628.md) · [kimi-k3.1-pro-highspeed](kimi-k3.1-pro-highspeed.md) · [claude-fable-5-1](claude-fable-5-1.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
