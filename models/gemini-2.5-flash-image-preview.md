[模型指南](../README.md) / [图像生成与编辑](../README.md#image)

# gemini-2.5-flash-image-preview：预览版编辑对照

Gemini 2.5 Flash Image Preview 可用来与同系列无后缀标识比较局部修改效果。

[在 ModbAPI 核对 gemini-2.5-flash-image-preview 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-2.5-flash-image-preview&utm_term=markdown) · 历史记录

## 怎么试用？

给同一张室内照片换掉墙画，分别记录两个版本对窗框和墙面色温的保留程度。

## API 接入信息

模型 ID：`gemini-2.5-flash-image-preview`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图像生成与编辑 |
| 输入 | 文本、图片 |
| 输出 | 图片 |

接口路径：

- `/v1beta/models/gemini-2.5-flash-image-preview:generateContent`

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：gemini-2.5-flash-image-preview。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。



**相关条目**：[gemini-3.1-flash-image-preview](gemini-3.1-flash-image-preview.md) · [gemini-3-pro-image-preview](gemini-3-pro-image-preview.md) · [gemini-3.1-flash-image](gemini-3.1-flash-image.md)


## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
