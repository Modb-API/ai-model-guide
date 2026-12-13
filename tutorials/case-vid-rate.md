[自测题库](practice.md) / 镜头、帧率与视频验收

# 码率换算成文件体积

## 题目

```text
视频码率 8 Mbit/s，时长 15 秒，忽略音轨和封装。按十进制估算多少 MB？
```

## 参考答案

```text
15 MB
```

**常见误答**

```text
120 MB
```

得到 120 兆比特后还要除以每字节 8 位。注意小写 bit 与大写 B 的区别。

## 如何复测

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

[下一题：横屏转竖屏会保留哪个主体](case-vid-crop.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-vid-rate&utm_term=case-md)

## 配套工具

- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
