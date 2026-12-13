[返回模型指南](../README.md)

# 字幕开头同步、结尾慢了两秒，怎样校正？

固定平移只能修正恒定偏差。选取首尾两个声音锚点，区分偏移和比例误差。

[English](en-subtitle-drift.md)

## 练习材料

```text
音频锚点：10 秒、110 秒。
对应字幕：11 秒、113 秒。中间字幕为 62 秒。
```

## 准备样本

先算两端偏差，分别为 1 秒和 3 秒。截取中间一句作为校验点，暂不参与拟合。

## 执行对照

按 t新=10＋(t旧−11)×100÷102 换算每条字幕的开始和结束时间。回听中间句并检查相邻字幕。

## 判读结果

中间点应落在 60 秒。若首尾准确但中段仍跳动，查找剪辑断点，在每个连续片段重新选锚点。

[deepseek-asr](../models/deepseek-asr.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://kit.modbapi.com/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://kit.modbapi.com/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=subtitle-drift&utm_term=tutorial)
