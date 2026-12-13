[模型指南](../README.md) / [图像生成与编辑](../README.md#image)

# gpt-image-2.5：参考图复用

GPT Image 2.5 的配置列出单张参考图及五种画幅，适合从一张主图延伸多个尺寸。

[在 ModbAPI 核对 gpt-image-2.5 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

把方形花束图扩成横幅，保留全部花朵并在左侧留白，检查边缘是否出现重复花瓣。

## API 接入信息

模型 ID：`gpt-image-2.5`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图像生成与编辑 |
| 输入 | 文本 |
| 输出 | 文本、图片 |
| 分辨率 | 1k |
| 画幅 | 1:1、16:9、9:16、4:3、3:4 |
| 附件上限 | 1 个 |

接口路径：

- `/v1/images/generations`

**相关条目**：[gpt-image-2.5-flare](gpt-image-2.5-flare.md) · [gpt-image-2.5-sunburst](gpt-image-2.5-sunburst.md) · [gpt-image-2](gpt-image-2.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
