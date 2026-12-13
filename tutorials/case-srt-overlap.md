[自测题库](practice.md) / 语音转写与字幕时间轴

# 相邻字幕重叠多少毫秒

## 题目

```text
第一条结束于 00:00:05,100，第二条开始于 00:00:04,850。重叠多久？
```

## 参考答案

```text
250 毫秒
```

**常见误答**

```text
没有重叠
```

5100 − 4850 = 250。单轨不允许重叠时，可先核对原声再选择衔接点。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：固定偏移能修复逐渐增大的误差吗](case-srt-drift.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-srt-overlap&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
