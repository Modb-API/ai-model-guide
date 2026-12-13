[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# minimax-m3：大型代码库理解

MiniMax M3 面向软件开发与多步骤工具任务，可结合图片和视频定位项目中的交互逻辑。

[在 ModbAPI 核对 minimax-m3 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=minimax-m3&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/minimax-m3?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=minimax-m3&utm_term=markdown)

## 怎么试用？

对照录屏与界面代码，标出每次点击对应的状态更新，核对是否漏掉加载失败分支。

## API 接入信息

模型 ID：`minimax-m3`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |
| 输入 | 文本、图片、视频 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`
- `/v1/messages`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "minimax-m3",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：对照录屏与界面代码，标出每次点击对应的状态更新，核对是否漏掉加载失败分支。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

参考价：输入 $0.3、输出 $1.2 / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $12.0。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

[MiniMax M3 和 M4：一万次请求的参考预算](../tutorials/minimax-budget.md) · [分组汇总漏掉最后一组，怎样写最小回归测试？](../tutorials/code-group.md) · [一次合格输出到底花了多少？](../tutorials/cost-success.md)

**相关条目**：[minimax-m4](minimax-m4.md) · [claude-opus-4-8](claude-opus-4-8.md) · [claude-opus-5-5](claude-opus-5-5.md)


## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [模型参考价历史](https://modb-api.github.io/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://platform.minimax.io/docs/pricing/overview)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
