[返回模型指南](../README.md)

# 中文旁白怎样用停顿区分标题和正文？

同一段话只改标点和分段，比较听者能否辨认标题结束的位置。

## 练习材料

```text
标题：山里的第一场雪
正文：清晨六点，窗外已经白了。
```

## 准备样本

准备标题后接逗号的版本和标题独立成段的版本。固定可用音色和速度，不向听者展示文本。

## 执行对照

导出两段音频，统一播放响度。让听者在标题结束时按暂停，再在波形上标出“雪”和“清”的边界。

## 判读结果

若两版都被听成一句，分段合成并在剪辑时插入 350 毫秒静音做第三版。比较误断位置，不以时长单独判优。

[deepseek-tts](../models/deepseek-tts.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=audio-pauses&utm_term=tutorial)
