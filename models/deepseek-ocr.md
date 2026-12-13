[模型指南](../README.md) / [搜索与文档识别](../README.md#tools)

# deepseek-ocr：版面文字识别

DeepSeek OCR 可从文档或图片中提取文字与布局信息，适合扫描资料入库前的内容还原。

[在 ModbAPI 核对 deepseek-ocr 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-ocr&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/deepseek-ocr?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-ocr&utm_term=markdown)

## 怎么试用？

选一页含双栏和跨列表格的扫描件，核对阅读顺序、表头及小数点。

## API 接入信息

模型 ID：`deepseek-ocr`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 搜索与文档识别 |

接口路径：

- `/v1/tools/ocr`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search、deepseek-ocr

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：deepseek-ocr。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：只有关键词时用 Search 找候选网页，有确切网址时用 Fetch 读取正文，扫描件或图片则用 OCR。保留原始链接或页码，方便回查。

[DeepSeek OCR 和视觉问答：表格抽取怎么验收？](../tutorials/ocr-table.md) · [知识库索引表格时怎样保留列头和单位？](../tutorials/rag-tables.md) · [双栏扫描件如何恢复正确阅读顺序？](../tutorials/ocr-columns.md) · [标签 OCR 怎样保住前导零和字母 O？](../tutorials/ocr-zeros.md) · [规格表脚注怎样绑定到正确的型号？](../tutorials/ocr-footnote.md)

**相关条目**：[deepseek-fetch](deepseek-fetch.md) · [deepseek-search](deepseek-search.md) · [deepseek-asr](deepseek-asr.md)


## 配套工具

- [Gemini 多模态示例](https://modb-api.github.io/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/ocr)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
