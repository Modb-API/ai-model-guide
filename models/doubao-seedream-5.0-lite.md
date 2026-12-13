[模型指南](../README.md) / [图像生成与编辑](../README.md#image)

# doubao-seedream-5.0-lite：电商图批量草稿

豆包 Seedream 5.0 Lite 适合在选定正式构图前测试多套商品图方向。

[在 ModbAPI 核对 doubao-seedream-5.0-lite 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedream-5.0-lite&utm_term=markdown) · 历史记录

## 怎么试用？

给同一款帆布包安排通勤、野餐和旅行三个场景，逐张检查肩带数量与主体比例。

## API 接入信息

模型 ID：`doubao-seedream-5.0-lite`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图像生成与编辑 |

接口路径：

- `/v1/images/generations`

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：doubao-seedream-5.0-lite。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。



**相关条目**：[grok-imagine-image-2.0](grok-imagine-image-2.0.md) · [gemini-3-pro-image](gemini-3-pro-image.md) · [gemini-3-pro-image-preview](gemini-3-pro-image-preview.md)


## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
