[自测题库](practice.md) / 镜头、帧率与视频验收

# 声画错位要移动几帧

## 题目

```text
25 fps，拍手画面比声音晚 120 毫秒，保持声音不动。画面应如何对齐？
```

## 参考答案

```text
提前 3 帧
```

**常见误答**

```text
延后 3 帧
```

每帧 40 毫秒，偏差等于三帧。画面原本更晚，继续延后会放大偏差。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：码率换算成文件体积](case-vid-rate.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-sync&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
