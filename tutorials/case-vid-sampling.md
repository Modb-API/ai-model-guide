[自测题库](practice.md) / 镜头、帧率与视频验收

# 等间隔抽帧会不会错过动作

## 题目

```text
每整秒抽一帧。动作只在 1.2 到 1.6 秒出现。样本能看到动作吗？
```

## 参考答案

```text
看不到
```

**常见误答**

```text
能在第 1 秒看到
```

相邻采样点为 1.0 和 2.0，都落在动作之外。可在附近增加 1.4 秒的样本。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：如何区分横移与摇镜](case-vid-pan.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-sampling&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
