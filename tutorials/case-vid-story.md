[自测题库](practice.md) / 镜头、帧率与视频验收

# 分镜脚本的动作时间预算

## 题目

```text
8 秒短片，开头静止 1 秒，结尾停留 2 秒。中间两个连续动作等长，各能用多久？
```

## 参考答案

```text
2.5 秒
```

**常见误答**

```text
4 秒
```

动作段总计 8 − 1 − 2 = 5 秒。两段的分界为 3.5 秒，第二段在 6 秒结束。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：声画错位要移动几帧](case-vid-sync.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-story&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
