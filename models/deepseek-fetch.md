[模型指南](../README.md) / [搜索与文档识别](../README.md#tools)

# deepseek-fetch：网页正文提取

DeepSeek Fetch 接受已知网页地址，返回标题和 Markdown 正文。它适合获取指定页面，并不负责发现链接。

[在 ModbAPI 核对 deepseek-fetch 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

用一篇有目录与代码块的公开文档做样本，检查标题层级、代码缩进以及正文是否夹带导航文字。

## API 接入信息

模型 ID：`deepseek-fetch`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 搜索与文档识别 |

接口路径：

- `/v1/tools/fetch`

**相关条目**：[deepseek-ocr](deepseek-ocr.md) · [deepseek-search](deepseek-search.md) · [deepseek-asr](deepseek-asr.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/search)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
