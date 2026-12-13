[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# grok-4.7-build-fast：小步代码修改

目录列出对话和 Responses 两种协议。可用一条带边界条件的修复请求检查输出是否便于直接评审。

[在 ModbAPI 核对 grok-4.7-build-fast 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.7-build-fast&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/grok-4-7-build-fast?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.7-build-fast&utm_term=markdown)

## 怎么试用？

函数 first(xs) 直接返回 xs[0]，要求空列表返回 None。输出最小 Python 补丁与两个测试，保留首项为 0 的行为。

## API 接入信息

模型 ID：`grok-4.7-build-fast`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

- `/v1/chat/completions`
- `/v1/responses`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "grok-4.7-build-fast",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：函数 first(xs) 直接返回 xs[0]，要求空列表返回 None。输出最小 Python 补丁与两个测试，保留首项为 0 的行为。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[滑动窗口最后一组数据为什么丢了？](../tutorials/code-window.md) · [百分比分摊后总和为 99，怎样补齐最后一格？](../tutorials/code-round.md) · [搜索框旧结果覆盖新结果，怎样稳定复现？](../tutorials/code-async.md)

**相关条目**：[claude-opus-4-8](claude-opus-4-8.md) · [claude-sonnet-4-5-20250929](claude-sonnet-4-5-20250929.md) · [claude-sonnet-4-6](claude-sonnet-4-6.md)


## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
