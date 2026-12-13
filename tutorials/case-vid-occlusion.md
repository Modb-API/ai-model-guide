[自测题库](practice.md) / 镜头、帧率与视频验收

# 遮挡后主体一致性怎么检查

## 题目

```text
红杯从柱子后经过，重新出现时杯柄由左变右，镜头固定且杯子只平移。是否满足要求？
```

## 参考答案

```text
不满足
```

**常见误答**

```text
满足，颜色一致
```

纯平移不改变把手朝向。比较遮挡前后的纹理、把手与杯身对应关系，颜色匹配不足以判定连续。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：分镜脚本的动作时间预算](case-vid-story.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-occlusion&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
