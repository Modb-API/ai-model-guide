[返回模型指南](../README.md)

# Grok Imagine Video 1.5 与 Lite：1080p 怎么看？

目录将 1.5 的原生高清和 Lite 的放大输出分开标注。像素尺寸相同并不意味着细节相同。

## 准备样本

选一张包含窗格、树叶和砖缝的参考图，固定五秒、相同画幅、镜头缓慢前推。先核对两条路线允许的输入。

## 执行对照

抽取第 1、3、5 秒附近的画面，按原尺寸比较窗格是否扭曲，再连续播放检查树叶闪烁。

## 判读结果

若最终只在小屏播放，也按实际尺寸盲看一次。以可交付片段的成本选路由，不按文件分辨率单独排序。

[grok-imagine-video-1.5](../models/grok-imagine-video-1.5.md) · [grok-imagine-video-1.5-lite](../models/grok-imagine-video-1.5-lite.md)

## 配套工具

- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-hd&utm_term=tutorial)
