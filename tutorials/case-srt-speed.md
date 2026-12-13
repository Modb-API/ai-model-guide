[自测题库](practice.md) / 语音转写与字幕时间轴

# 字幕每秒阅读字数怎么计算

## 题目

```text
一条字幕 18 个计数字符，显示 1.5 秒，题设上限每秒 10 字。是否合格？
```

## 参考答案

```text
不合格，每秒 12 字
```

**常见误答**

```text
合格，每秒 9 字
```

18 除以 1.5 等于 12。保留全部文字至少要 1.8 秒，否则可在不改含义的前提下精简。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：毫秒相加如何跨分钟](case-srt-carry.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-srt-speed&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
