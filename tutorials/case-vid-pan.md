[自测题库](practice.md) / 镜头、帧率与视频验收

# 如何区分横移与摇镜

## 题目

```text
要求摄影机原地向右转，机位中心不动。应写向右摇镜还是平行右移？
```

## 参考答案

```text
向右摇镜
```

**常见误答**

```text
平行右移
```

摇镜改变朝向，平移改变位置。提示词补充“固定机位、只转方向”，对照前后景相对运动。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：固定主体时如何检查漂移](case-vid-anchor.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-pan&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
