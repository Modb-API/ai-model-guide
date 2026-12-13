[模型指南](../README.md) / [图像生成与编辑](../README.md#image)

# nano-banana-2：Nano Banana 2 别名

Nano Banana 2 在快照中映射到 Gemini 3.1 Flash Image。使用原生路径时，模型名已经写在 URL 中。

[在 ModbAPI 核对 nano-banana-2 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=nano-banana-2&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/nano-banana-2?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=nano-banana-2&utm_term=markdown)

## 怎么试用？

从同一张手绘草图生成两种配色的图标，比较别名与完整路径下的轮廓保留情况。

## API 接入信息

模型 ID：`nano-banana-2`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图像生成与编辑 |
| 输入 | 文本、图片 |
| 输出 | 文本、图片 |

接口路径：

- `/v1beta/models/gemini-3.1-flash-image:generateContent`

## 如何接入和核算费用？

2026-12-13 公开目录列出：gemini、openai、image-generation

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/images/generations \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "nano-banana-2",
  "prompt": "生成一幅关于「Nano Banana 2 别名」的极简插画，主体居中，背景纯白，无文字。",
  "n": 1
}'
```

此例只验证文生图。检查 data 中的图片地址或编码内容。参考图编辑需另行确认上传方式。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。

[Nano Banana 2 和 Pro：商品图怎样比光线？](../tutorials/banana-light.md) · [Nano Banana 2 与 Gemini Flash Image：别名怎么迁移？](../tutorials/banana-alias.md) · [局部换色后如何检查未编辑区域？](../tutorials/image-mask.md) · [白底抠图后怎样找出白边和假透明？](../tutorials/image-transparency.md)

**相关条目**：[gemini-3.1-flash-image](gemini-3.1-flash-image.md) · [nano-banana-2.1](nano-banana-2.1.md) · [nano-banana-pro](nano-banana-pro.md)


## 配套工具

- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://aistudio.google.com/docs/pricing)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
