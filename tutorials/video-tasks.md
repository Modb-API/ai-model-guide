[返回模型指南](../README.md)

# 视频任务提交后怎样避免重复计费？

生成任务可能在客户端断线后继续执行。网络超时不能用来判断服务端没有接收请求。

## 准备样本

提交前保存本地镜头编号、请求时间和参数摘要。收到任务 id 后立即关联到镜头编号。

## 执行对照

对兼容视频接口用 GET /v1/videos/{id} 查状态。等待时逐步拉长查询间隔，成功后再取内容。

## 判读结果

遇到断线先查任务记录；没有 id 时先对账。不要把查询失败视为创建失败，只有确认需要新任务时才重新提交。

[seedance2.5](../models/seedance2.5.md) · [grok-imagine-video](../models/grok-imagine-video.md)

## 配套工具

- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。
- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=video-tasks&utm_term=tutorial)
