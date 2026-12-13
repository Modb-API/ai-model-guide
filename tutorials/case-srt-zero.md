[自测题库](practice.md) / 语音转写与字幕时间轴

# 字幕提前到负时间怎么处理

## 题目

```text
字幕为 0.2 到 1.2 秒，整轨提前 0.5 秒。规定仅裁去零点前部分。新范围？
```

## 参考答案

```text
0 到 0.7 秒
```

**常见误答**

```text
0 到 1.0 秒
```

平移得到 −0.3 到 0.7，只截掉负起点。若强行保持原时长，结束点也会被推迟。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：英文转写的词错率](case-asr-wer.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-srt-zero&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
