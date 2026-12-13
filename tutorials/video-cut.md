[返回模型指南](../README.md)

# 两个镜头怎样用动作接点保持连续？

从远景切近景时，手部动作容易重复。给两个片段共用一个可观察的切换状态。

## 练习材料

```text
镜头 A：右手提壶靠近杯口，尚未出水。
镜头 B：壶嘴同向，第一滴水落进杯中。
```

## 准备样本

在分镜表写下手别、壶嘴方向、杯内水位和是否出水。两个片段都多留一点切换前后的动作。

## 执行对照

从 A 找最后一个未出水帧，从 B 找第一滴出现的帧。并排查看四项状态后再接到时间线上。

## 判读结果

正确衔接只出现一次开始倒水，水位不会回落。若近景已经半杯水，重做 B 的起始状态，转场淡化无法补回缺失动作。

[seedance2.0](../models/seedance2.0.md) · [seedance2.5](../models/seedance2.5.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=video-cut&utm_term=tutorial)
