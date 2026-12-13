[返回模型指南](../README.md)

# 视频里两个相似物体交错，怎样检查身份互换？

物体遮挡后可能交换颜色或运动方向。用两条带标记的轨迹记录遮挡前后的对应关系。

## 练习材料

```text
红条纹球从左向右，蓝圆点球从右向左。两球在中央短暂重叠，然后继续直行。
```

## 准备样本

先画每个球的起点、终点和纹样。生成短样后从重叠前、重叠中和分开后的画面各取一帧。

## 执行对照

在分开后逐帧向前追踪，分别记录颜色、纹样和方向。完全遮挡时标记不可见，不编造内部路径。

## 判读结果

结尾红条纹在右、蓝圆点在左。若只保留颜色却换了纹样，减少遮挡长度或让两条路径略微错开再试。

[grok-imagine-video-1.5](../models/grok-imagine-video-1.5.md) · [seedance2.0mini](../models/seedance2.0mini.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=video-subject&utm_term=tutorial)
