[自测题库](practice.md) / 镜头、帧率与视频验收

# 固定主体时如何检查漂移

## 题目

```text
要求标志中心横坐标保持 500，容差 ±5。三帧为 498、506、501。是否通过？
```

## 参考答案

```text
不通过，第二帧超限
```

**常见误答**

```text
通过，均值接近 500
```

最大绝对偏差为 6。逐帧约束不能用平均位置替代，短促抖动会被均值掩盖。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：循环动画为什么会停顿一帧](case-vid-loop.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-anchor&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
