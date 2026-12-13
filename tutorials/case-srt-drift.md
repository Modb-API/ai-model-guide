[自测题库](practice.md) / 语音转写与字幕时间轴

# 固定偏移能修复逐渐增大的误差吗

## 题目

```text
开头字幕同步，十分钟时字幕慢一秒，二十分钟时慢两秒。只平移整轨能否全程对齐？
```

## 参考答案

```text
不能，需要校正时间比例
```

**常见误答**

```text
整体提前两秒即可
```

误差随时长增长。用首尾两个对应点拟合时间比例，再检查中段；整体提前会破坏原本对齐的开头。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：字幕每秒阅读字数怎么计算](case-srt-speed.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-srt-drift&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
