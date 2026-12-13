[自测题库](practice.md) / 镜头、帧率与视频验收

# 横屏转竖屏会保留哪个主体

## 题目

```text
1920×1080 居中截取宽 608 的竖幅。两人横坐标 400 和 1000，谁在画面内？
```

## 参考答案

```text
仅 1000 处的人
```

**常见误答**

```text
两人都在
```

可见区间为 [656,1264)，400 落在左侧外部。若要两人同框，需重新构图或补边。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：五秒短片的总帧数](case-vid-frames.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-crop&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
