[返回模型指南](../README.md)

# Seedance Fast 和 Mini：如何打样？

打样阶段先判断运镜是否可用。把分辨率设为两者都列出的 720p，避免把规格不同误判为质量不同。

## 准备样本

做一段四秒竖屏样片：蓝色纸船从左至右驶过拱桥，固定机位，无切镜。

## 执行对照

按每秒一帧记录纸船位置、是否穿过桥墩、颜色是否改变。重复几次，并分别保存提交和完成时刻。

## 判读结果

预览时间优先看端到端耗时。若某路由更快但频繁穿模，用总等待时间除以合格片段数重新比较。

[seedance2.0fast](../models/seedance2.0fast.md) · [seedance2.0mini](../models/seedance2.0mini.md)

## 配套工具

- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。
- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance-draft&utm_term=tutorial)
