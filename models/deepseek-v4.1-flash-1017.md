[模型指南](../README.md) / [图文与视频理解](../README.md#vision)

# deepseek-v4.1-flash-1017：图文版本回归

DeepSeek V4.1 Flash 1017 是目录记录的具体版本，可作为图文抽取与工具选择的回归基准。

[在 ModbAPI 核对 deepseek-v4.1-flash-1017 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4.1-flash-1017&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/deepseek-v4-1-flash-1017?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4.1-flash-1017&utm_term=markdown)

## 怎么试用？

从一张行程单提取车次与日期，要求缺失座位号返回空值，和同系列别名比较。

## API 接入信息

模型 ID：`deepseek-v4.1-flash-1017`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图文与视频理解 |
| 输入 | 文本、图片 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`
- `/v1/responses`
- `/v1/messages`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "deepseek-v4.1-flash-1017",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：从一张行程单提取车次与日期，要求缺失座位号返回空值，和同系列别名比较。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。

[两版界面找差异，如何过滤整页位移？](../tutorials/vision-overlay.md)

**相关条目**：[deepseek-flash](deepseek-flash.md) · [gemini-3-flash-preview](gemini-3-flash-preview.md) · [gemini-3.1-pro-preview](gemini-3.1-pro-preview.md)


## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
