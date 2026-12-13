[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# claude-sonnet-4-6：前端组件改造

Claude Sonnet 4.6 适合日常编程和技术写作，可同时处理组件改动与使用说明。

[在 ModbAPI 核对 claude-sonnet-4-6 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-4-6&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/claude-sonnet-4-6?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-4-6&utm_term=markdown)

## 怎么试用？

把点击展开的菜单改成键盘也能操作，列出焦点顺序，检查 Esc 关闭后焦点是否返回按钮。

## API 接入信息

模型 ID：`claude-sonnet-4-6`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |

接口路径：

- `/v1/messages`

## 如何接入和核算费用？

2026-12-13 公开目录列出：anthropic、openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "claude-sonnet-4-6",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：把点击展开的菜单改成键盘也能操作，列出焦点顺序，检查 Esc 关闭后焦点是否返回按钮。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[Claude Sonnet 和 Opus：发布说明怎么验收？](../tutorials/claude-reviews.md) · [把客服对话整理成可复现的缺陷报告](../tutorials/issue-form.md) · [排班冲突检测：首尾相接算不算重叠？](../tutorials/code-interval.md)

**相关条目**：[claude-sonnet-4-5-20250929](claude-sonnet-4-5-20250929.md) · [claude-opus-4-8](claude-opus-4-8.md) · [claude-sonnet-5](claude-sonnet-5.md)


## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [Claude 工具调用示例](https://modb-api.github.io/claude-api-examples/)：逐步查看 Messages 请求、工具选择和结果回传，检查工具调用 ID 如何对应。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
