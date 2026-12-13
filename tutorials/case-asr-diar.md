[自测题库](practice.md) / 语音转写与字幕时间轴

# 说话人标签互换一定算错吗

## 题目

```text
参考中甲说第一句、乙说第二句。预测中 S2 说第一句、S1 说第二句。只评聚类，是否正确？
```

## 参考答案

```text
正确，可一一映射
```

**常见误答**

```text
错误，编号顺序反了
```

匿名编号没有固定身份。先建立 S2 对甲、S1 对乙的全局映射，再检查后续片段是否保持一致。

## 如何复测

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

[下一题：语音合成的停顿预算](case-tts-pause.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-asr-diar&utm_term=case-md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
