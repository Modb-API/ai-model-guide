[模型指南](../README.md) / [搜索与文档识别](../README.md#tools)

# deepseek-fetch：网页正文提取

DeepSeek Fetch 接受已知网页地址，返回标题和 Markdown 正文。它适合获取指定页面，并不负责发现链接。

[在 ModbAPI 核对 deepseek-fetch 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-fetch&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/deepseek-fetch?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-fetch&utm_term=markdown)

## 怎么试用？

用一篇有目录与代码块的公开文档做样本，检查标题层级、代码缩进以及正文是否夹带导航文字。

## API 接入信息

模型 ID：`deepseek-fetch`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 搜索与文档识别 |

接口路径：

- `/v1/tools/fetch`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search、deepseek-fetch

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：deepseek-fetch。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：只有关键词时用 Search 找候选网页，有确切网址时用 Fetch 读取正文，扫描件或图片则用 OCR。保留原始链接或页码，方便回查。

[DeepSeek Search 与 Fetch：从搜索结果到原文核验](../tutorials/deepseek-search.md)

**相关条目**：[deepseek-ocr](deepseek-ocr.md) · [deepseek-search](deepseek-search.md) · [deepseek-asr](deepseek-asr.md)


## 配套工具

- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/search)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
