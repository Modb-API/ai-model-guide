[自测题库](practice.md) / 语音转写与字幕时间轴

# 语音合成的停顿预算

## 题目

```text
四句话朗读共 9 秒，仅在相邻句子间停顿 0.4 秒。合成后时长？
```

## 参考答案

```text
10.2 秒
```

**常见误答**

```text
10.6 秒
```

四句只有三个内部边界，停顿合计 1.2 秒。题设不含片尾静音。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：逐位朗读编号如何保留零](case-tts-number.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-tts-pause&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
