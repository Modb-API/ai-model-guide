[自测题库](practice.md) / 镜头、帧率与视频验收

# 循环动画为什么会停顿一帧

## 题目

```text
每帧前进 90 度，已有 0、90、180、270。无缝循环时要再附加 360 度帧吗？
```

## 参考答案

```text
不要
```

**常见误答**

```text
要
```

360 度和下一轮的 0 度重合。保留重复端点会使衔接位置连续两帧静止。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：遮挡后主体一致性怎么检查](case-vid-occlusion.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-loop&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
