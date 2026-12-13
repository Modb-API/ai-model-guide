[返回模型指南](../README.md)

# 多音字旁白怎样建立发音验收表？

相同汉字在不同短语里读音不同。把前后文和预期读法一起交给审听者。

## 练习材料

```text
银行门口有一行字，提醒行人慢行。
```

## 准备样本

给四个“行”按顺序编号，先写好参考读音 háng、háng、xíng、xíng。完整句合成一次，保留原始文稿。

## 执行对照

盲听逐字打勾；再拆成“银行门口有一行字”和“提醒行人慢行”两段，确认哪处受上下文影响。

## 判读结果

若只有“一行字”误读，可试改为“一排字”再试听。需逐字还原原稿时保留原句并人工补录该片段。

[deepseek-tts](../models/deepseek-tts.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=audio-name&utm_term=tutorial)
