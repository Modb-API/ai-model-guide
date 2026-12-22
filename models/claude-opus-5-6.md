[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# claude-opus-5-6：跨服务分页迁移

Claude Opus 5.6 适合需要同时阅读接口定义、服务端查询和客户端代码的改造任务。可以让它追踪一个排序字段如何影响分页游标和旧版客户端，再逐项检查迁移方案。

[在 ModbAPI 核对 claude-opus-5-6 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-5-6&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-opus-5-6?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-5-6&utm_term=markdown)

## 怎么试用？

订单按创建时间倒序排列，每页 2 条。A、B、C 三笔订单的时间均为 10:00，D 为 09:59。旧游标只保存时间，查询条件为早于该时间。请解释漏单原因，给出服务端排序、下一页条件和旧客户端过渡方案。若同一时间按编号升序，两页应分别为 A、B 和 C、D，重试第一页不能改变顺序。

## API 接入信息

模型 ID：`claude-opus-5-6`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |
| 输入 | 文本、图片 |
| 输出 | 文本 |

接口路径：

- `/v1/messages`
- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-23 公开目录列出：anthropic、openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "claude-opus-5-6",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：订单按创建时间倒序排列，每页 2 条。A、B、C 三笔订单的时间均为 10:00，D 为 09:59。旧游标只保存时间，查询条件为早于该时间。请解释漏单原因，给出服务端排序、下一页条件和旧客户端过渡方案。若同一时间按编号升序，两页应分别为 A、B 和 C、D，重试第一页不能改变顺序。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $4、输出 $20 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $180。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[排行榜同分时怎样保证翻页顺序稳定？](../tutorials/code-sort.md)

**相关条目**：[claude-opus-5-5](claude-opus-5-5.md) · [claude-sonnet-5-6](claude-sonnet-5-6.md) · [claude-opus-4-8](claude-opus-4-8.md)


## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://kit.modbapi.com/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-23 · [快照附带的参考资料](https://modbapi.com/edge-api/pricing)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
