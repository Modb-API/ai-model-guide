[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# claude-sonnet-5-6：修复异步搜索结果错位

Claude Sonnet 5.6 适合定位范围明确的界面缺陷。可以把搜索框截图和请求时序一起交给模型，让它区分界面现象与代码原因，给出最小修改和能稳定复现问题的测试。

[在 ModbAPI 核对 claude-sonnet-5-6 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-5-6&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-sonnet-5-6?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-5-6&utm_term=markdown)

## 怎么试用？

用户先搜索“茶”，随后清空输入框。清空时不发新请求，旧请求稍后返回“茶叶”。请写出最小修复和两条不用计时器的测试，分别模拟迟到的成功与失败。验收时列表应保持为空，不显示旧错误，加载状态也应结束。解释为什么只在发送新请求时递增序号还不够。

## API 接入信息

模型 ID：`claude-sonnet-5-6`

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
  "model": "claude-sonnet-5-6",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：用户先搜索“茶”，随后清空输入框。清空时不发新请求，旧请求稍后返回“茶叶”。请写出最小修复和两条不用计时器的测试，分别模拟迟到的成功与失败。验收时列表应保持为空，不显示旧错误，加载状态也应结束。解释为什么只在发送新请求时递增序号还不够。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $2、输出 $10 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $90。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[搜索框旧结果覆盖新结果，怎样稳定复现？](../tutorials/code-async.md)

**相关条目**：[claude-opus-5-6](claude-opus-5-6.md) · [claude-sonnet-4-5-20250929](claude-sonnet-4-5-20250929.md) · [claude-sonnet-4-6](claude-sonnet-4-6.md)


## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://kit.modbapi.com/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-23 · [快照附带的参考资料](https://modbapi.com/edge-api/pricing)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
