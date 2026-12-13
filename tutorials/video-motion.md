[返回模型指南](../README.md)

# 固定机位拍移动物体，怎样识别镜头偷移？

只观察主体会把镜头平移误当成物体运动。用背景参照点分离两种变化。

## 练习材料

```text
桌面小车向右直行，后墙贴十字标记，固定相机，不变焦。
```

## 准备样本

抽取首、中、末三帧，记录车头与十字中心的横坐标。统一到同一分辨率，避免预览缩放干扰。

## 执行对照

例：车头从 100 到 320，标记从 400 到 450。计算车头相对标记的位移，再检查第二个背景点。

## 判读结果

相对右移 170 像素，背景也移了 50 像素。若要求机位固定，这版需返工；两背景点距离改变时另查变焦。

[seedance2.5](../models/seedance2.5.md) · [grok-imagine-video](../models/grok-imagine-video.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=video-motion&utm_term=tutorial)
