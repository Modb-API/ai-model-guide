[自测题库](practice.md) / 镜头、帧率与视频验收

# 逐帧剪辑怎么计算片段长度

## 题目

```text
30 fps，保留第 60 帧到第 119 帧，含两端。片段多长？
```

## 参考答案

```text
2 秒
```

**常见误答**

```text
约 1.97 秒
```

包含两端时帧数为 119 − 60 + 1 = 60。再除以 30，避免丢掉末帧。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：交叉淡化后的实际总时长](case-vid-transition.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-cut&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
