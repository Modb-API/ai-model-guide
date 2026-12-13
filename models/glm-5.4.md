[模型指南](../README.md) / [对话与推理](../README.md#chat)

# glm-5.4：中文工单分流

目录提供兼容对话路由。中文工单可先检查多意图与否定表达，再决定是否接入自动分派。

[在 ModbAPI 核对 glm-5.4 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.4&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/glm-5-4?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.4&utm_term=markdown)

## 怎么试用？

把“不要退款，请补发漏寄的配件，顺便更正地址”分成两个待办，禁止创建退款单。

## API 接入信息

模型 ID：`glm-5.4`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "glm-5.4",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：把“不要退款，请补发漏寄的配件，顺便更正地址”分成两个待办，禁止创建退款单。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。



**相关条目**：[glm-5.3](glm-5.3.md) · [claude-haiku-4-5](claude-haiku-4-5.md) · [claude-haiku-4-5-20251001](claude-haiku-4-5-20251001.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
