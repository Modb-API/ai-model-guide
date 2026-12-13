[模型指南](../README.md) / [视频生成](../README.md#video)

# grok-imagine-video-1.5-lite：单图视频预演

Grok Imagine Video 1.5 Lite 支持单图起稿。目录说明其 1080p 来自 720p 放大，适合与原生输出对照。

[在 ModbAPI 核对 grok-imagine-video-1.5-lite 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

用带织物纹理的背包做转台短片，比较放大前后的纹路和边缘闪烁。

## API 接入信息

模型 ID：`grok-imagine-video-1.5-lite`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 文本、图片 |
| 输出 | 视频 |
| 分辨率 | 480p、720p、1080p |
| 画幅 | 16:9、9:16、1:1、4:3、3:4、3:2、2:3、21:9、5:2 |
| 时长 | 1–15 秒 |
| 附件上限 | 1 个 |

接口路径：

- `/v1/videos`

**相关条目**：[grok-imagine-video-1.5](grok-imagine-video-1.5.md) · [grok-imagine-video](grok-imagine-video.md) · [doubao-seedance-2-5-260628](doubao-seedance-2-5-260628.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://docs.grok.com/developers/models/grok-imagine-video-1.5-lite)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
