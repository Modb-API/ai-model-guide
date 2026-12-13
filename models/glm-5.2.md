[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# glm-5.2：大型项目迁移

GLM 5.2 面向长上下文开发，适合对照多份接口规范拆解迁移任务。

[在 ModbAPI 核对 glm-5.2 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.2&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/glm-5-2?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.2&utm_term=markdown)

## 怎么试用？

对比两版接口及三个调用方，列出仍依赖旧字段的位置，逐个核查文件名和迁移顺序。

## API 接入信息

模型 ID：`glm-5.2`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

快照未注明路径，请先确认接入协议。

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "glm-5.2",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：对比两版接口及三个调用方，列出仍依赖旧字段的位置，逐个核查文件名和迁移顺序。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $8、输出 $28 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $300。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[GLM 5.2 和 5.3：结构化输出如何评分？](../tutorials/glm-json.md) · [Python 浅拷贝为什么会污染下一次请求？](../tutorials/code-copy.md) · [百分比分摊后总和为 99，怎样补齐最后一格？](../tutorials/code-round.md)

**相关条目**：[claude-opus-5-5](claude-opus-5-5.md) · [claude-sonnet-4-5-20250929](claude-sonnet-4-5-20250929.md) · [claude-sonnet-5](claude-sonnet-5.md)


## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
