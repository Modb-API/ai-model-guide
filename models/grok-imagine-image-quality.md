[模型指南](../README.md) / [图像生成与编辑](../README.md#image)

# grok-imagine-image-quality：旧版图像标识迁移

Grok Imagine Image Quality 是历史兼容标识。迁移前可先与常规图像入口对照实际映射与参数支持。

[在 ModbAPI 核对 grok-imagine-image-quality 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

用同一张旧项目样图执行局部重绘，比较新旧入口接受的参考图数量和输出尺寸。

## API 接入信息

模型 ID：`grok-imagine-image-quality`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图像生成与编辑 |
| 输入 | 文本、图片 |
| 输出 | 图片 |
| 分辨率 | 1k、2k |
| 画幅 | auto、1:1、16:9、9:16、4:3、3:4、3:2、2:3、2:1、1:2、19.5:9、9:19.5、20:9、9:20 |
| 附件上限 | 3 个 |

接口路径：

- `/v1/images/generations`

**相关条目**：[grok-imagine-image](grok-imagine-image.md) · [grok-imagine-image-2.0](grok-imagine-image-2.0.md) · [gemini-2.5-flash-image](gemini-2.5-flash-image.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://docs.grok.com/developers/migration/imagine-image-quality-nov-2)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
