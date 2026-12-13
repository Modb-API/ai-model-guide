[自测题库](practice.md) / 镜头、帧率与视频验收

# 高帧率素材如何做慢动作

## 题目

```text
录制 2 秒、120 fps，保留全部帧按 30 fps 播放。成片时长？
```

## 参考答案

```text
8 秒
```

**常见误答**

```text
0.5 秒
```

原素材含 240 帧，每秒展示 30 帧需要 8 秒。改变回放速率与抽帧保持时长是两种操作。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：等间隔抽帧会不会错过动作](case-vid-sampling.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-speed&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
