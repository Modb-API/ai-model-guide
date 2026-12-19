[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# gpt-6.1-terra：兼容接口迁移

该目录项列出 Chat Completions。在从其他客户端迁移时应先验证对话路径，不直接沿用 Responses 请求体。

[在 ModbAPI 核对 gpt-6.1-terra 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.1-terra&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/gpt-6-1-terra?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.1-terra&utm_term=markdown)

## 怎么试用？

把输入“你好”转换成最小 messages 数组，只返回 JSON。检查 role 与 content，确认不包含 input 字段。

## API 接入信息

模型 ID：`gpt-6.1-terra`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-19 公开目录列出：openai、openai-response

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "gpt-6.1-terra",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：把输入“你好”转换成最小 messages 数组，只返回 JSON。检查 role 与 content，确认不包含 input 字段。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $1、输出 $5 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $45。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。



**相关条目**：[gpt-6-astra](gpt-6-astra.md) · [gpt-6.2-astra](gpt-6.2-astra.md) · [gpt-6.3-astra](gpt-6.3-astra.md)


## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://kit.modbapi.com/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-19

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
