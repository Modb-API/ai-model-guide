[自测题库](practice.md) / 语音转写与字幕时间轴

# 毫秒相加如何跨分钟

## 题目

```text
将 00:00:59,800 延后 350 毫秒。输出 SRT 时间戳。
```

## 参考答案

```text
00:01:00,150
```

**常见误答**

```text
00:00:60,150
```

统一为 59800 毫秒，加到 60150 后对 60000 取商和余数，再补齐三位毫秒。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：字幕提前到负时间怎么处理](case-srt-zero.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-srt-carry&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
