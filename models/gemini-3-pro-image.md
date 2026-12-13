[模型指南](../README.md) / [图像生成与编辑](../README.md#image)

# gemini-3-pro-image：视觉版式设计

Gemini 3 Pro Image 是图像生成与编辑标识，也是本目录 Nano Banana Pro 的目标路径。

[在 ModbAPI 核对 gemini-3-pro-image 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-pro-image&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/gemini-3-pro-image?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-pro-image&utm_term=markdown)

## 怎么试用？

设计三栏产品对比海报，要求主商品置中、两侧等宽，检查列宽和标题拼写。

## API 接入信息

模型 ID：`gemini-3-pro-image`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图像生成与编辑 |
| 输入 | 文本、图片 |
| 输出 | 文本、图片 |

接口路径：

- `/v1beta/models/gemini-3-pro-image:generateContent`

## 如何接入和核算费用？

2026-12-13 公开目录列出：gemini、openai、image-generation

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/images/generations \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "gemini-3-pro-image",
  "prompt": "生成一幅关于「视觉版式设计」的极简插画，主体居中，背景纯白，无文字。",
  "n": 1
}'
```

此例只验证文生图。检查 data 中的图片地址或编码内容。参考图编辑需另行确认上传方式。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。

[给海报留出真正能排字的空白区](../tutorials/image-negative.md) · [商品九宫格怎样统一视角与视觉尺寸？](../tutorials/image-grid.md)

**相关条目**：[nano-banana-pro](nano-banana-pro.md) · [gemini-3-pro-image-preview](gemini-3-pro-image-preview.md) · [gemini-3.1-flash-image](gemini-3.1-flash-image.md)


## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
