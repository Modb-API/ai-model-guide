[自测题库](practice.md) / 语音转写与字幕时间轴

# 怎样判断转写是否快于实时

## 题目

```text
60 秒音频用 15 秒完成，实时因子定义为处理时间除音频时长。结果是多少？
```

## 参考答案

```text
0.25
```

**常见误答**

```text
4
```

15 除以 60 得 0.25。4 是处理速度相对于实时的倍数，与实时因子互为倒数。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：整轨字幕提前了如何校正](case-srt-shift.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-audio-real&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
