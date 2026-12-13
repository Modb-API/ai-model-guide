[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# kimi-k2.7-code：代码库导读

Kimi K2.7 Code 面向项目级代码理解和修改，可先定位入口，再沿调用链解释业务规则。

[在 ModbAPI 核对 kimi-k2.7-code 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k2.7-code&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/kimi-k2-7-code?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k2.7-code&utm_term=markdown)

## 怎么试用？

给出路由和数据层代码，追踪一个字段从请求到落库的路径，核对每一步是否真有对应调用。

## API 接入信息

模型 ID：`kimi-k2.7-code`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

快照未注明路径，请先确认接入协议。

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "kimi-k2.7-code",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：给出路由和数据层代码，追踪一个字段从请求到落库的路径，核对每一步是否真有对应调用。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[Codex Auto Review 和 Kimi Code：如何验收审查意见？](../tutorials/code-review.md) · [Kimi Code 与 Highspeed：速度差异怎么量？](../tutorials/kimi-speed.md) · [重构默认参数：保留用户显式填写的零](../tutorials/code-zero.md) · [滑动窗口最后一组数据为什么丢了？](../tutorials/code-window.md) · [一对多关联把订单数放大，怎样修正聚合？](../tutorials/code-join.md)

**相关条目**：[kimi-k2.7-code-highspeed](kimi-k2.7-code-highspeed.md) · [grok-4.7-build-fast](grok-4.7-build-fast.md) · [claude-opus-4-8](claude-opus-4-8.md)


## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
