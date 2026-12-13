[自测题库](practice.md) / 语音转写与字幕时间轴

# 中文转写插入字如何计错

## 题目

```text
参考“今天下雨”，识别“今天下大雨”。不计标点，字错率 CER 为多少？
```

## 参考答案

```text
25%
```

**常见误答**

```text
20%
```

插入一个“大”，参考长度为四。用编辑距离 1 除以 4，不能使用预测文本长度。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：说话人标签互换一定算错吗](case-asr-diar.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-asr-cer&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
