[模型指南](../README.md) / [对话与推理](../README.md#chat)

# doubao-seed-2-1-pro-260628：带日期的豆包路由

豆包 Seed 2.1 Pro 的短横线标识包含版本后缀 260628，适合在配置中明确记录所用名称。

[在 ModbAPI 核对 doubao-seed-2-1-pro-260628 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seed-2-1-pro-260628&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/doubao-seed-2-1-pro-260628?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seed-2-1-pro-260628&utm_term=markdown)

## 怎么试用？

用日期标识提取一份周报的里程碑，检查返回模型标识与实际请求记录是否一致。

## API 接入信息

模型 ID：`doubao-seed-2-1-pro-260628`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search、doubao

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "doubao-seed-2-1-pro-260628",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：用日期标识提取一份周报的里程碑，检查返回模型标识与实际请求记录是否一致。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。



**相关条目**：[kimi-k3.1-pro-highspeed](kimi-k3.1-pro-highspeed.md) · [claude-fable-5-1](claude-fable-5-1.md) · [deepseek-v4-pro](deepseek-v4-pro.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
