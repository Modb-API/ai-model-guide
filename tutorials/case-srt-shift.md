[自测题库](practice.md) / 语音转写与字幕时间轴

# 整轨字幕提前了如何校正

## 题目

```text
台词实际开始于 00:00:03,200，字幕开始于 00:00:02,750。全轨固定偏移多少？
```

## 参考答案

```text
延后 450 毫秒
```

**常见误答**

```text
提前 450 毫秒
```

用实际起点减字幕起点，差为正。起止时间同时加 450，单条持续时间保持不变。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：相邻字幕重叠多少毫秒](case-srt-overlap.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-srt-shift&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
