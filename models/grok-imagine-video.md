[模型指南](../README.md) / [视频生成](../README.md#video)

# grok-imagine-video：视频编辑与续写

Grok Imagine Video 的目录配置上限为 720p，并列出参考图、编辑与视频续写用途。

[在 ModbAPI 核对 grok-imagine-video 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

续写镜头中小船靠岸的动作，逐帧检查接缝处船速、水波方向与光照变化。

## API 接入信息

模型 ID：`grok-imagine-video`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 文本、图片、视频 |
| 输出 | 视频 |
| 分辨率 | 480p、720p |
| 画幅 | 16:9、9:16、1:1、4:3、3:4、3:2、2:3、21:9、5:2 |
| 时长 | 1–15 秒 |
| 附件上限 | 7 个 |

接口路径：

- `/v1/videos`

**相关条目**：[grok-imagine-video-1.5](grok-imagine-video-1.5.md) · [grok-imagine-video-1.5-lite](grok-imagine-video-1.5-lite.md) · [doubao-seedance-2-5-260628](doubao-seedance-2-5-260628.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://docs.grok.com/developers/models/grok-imagine-video)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
