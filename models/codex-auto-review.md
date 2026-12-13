[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# codex-auto-review：变更审查

Codex Auto Review 是代码审查用途的标识。适合围绕已有变更检查行为回归，输出可复现的问题。

[在 ModbAPI 核对 codex-auto-review 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=codex-auto-review&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/codex-auto-review?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=codex-auto-review&utm_term=markdown)

## 怎么试用？

审查一段把小于改成小于等于的差异，只报告会改变行为的输入，要求给出最小测试样例。

## API 接入信息

模型 ID：`codex-auto-review`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

快照未注明路径，请先确认接入协议。

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：codex-auto-review。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[Codex Auto Review 和 Kimi Code：如何验收审查意见？](../tutorials/code-review.md)

**相关条目**：[claude-opus-4-8](claude-opus-4-8.md) · [claude-opus-5-5](claude-opus-5-5.md) · [claude-sonnet-4-5-20250929](claude-sonnet-4-5-20250929.md)


## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
