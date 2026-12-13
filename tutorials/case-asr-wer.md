[自测题库](practice.md) / 语音转写与字幕时间轴

# 英文转写的词错率

## 题目

```text
参考为 we need blue cups，识别为 we want cups。按最少词级编辑计算 WER。
```

## 参考答案

```text
50%
```

**常见误答**

```text
约 66.7%
```

need 替换为 want，删除 blue，共两次编辑。分母用参考中的四个词，而非识别出的三个词。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：中文转写插入字如何计错](case-asr-cer.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-asr-wer&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
