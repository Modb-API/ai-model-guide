[自测题库](practice.md) / 镜头、帧率与视频验收

# 五秒短片的总帧数

## 题目

```text
恒定 24 fps，时长 5 秒，第一帧编号为 0。最后一帧编号？
```

## 参考答案

```text
119
```

**常见误答**

```text
120
```

共有 5 × 24 = 120 帧。零起编号的最后一帧等于总数减一，编号 120 已是下一段起点。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：逐帧剪辑怎么计算片段长度](case-vid-cut.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-frames&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
