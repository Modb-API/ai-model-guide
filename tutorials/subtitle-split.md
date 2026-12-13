[返回模型指南](../README.md)

# 一条长字幕怎样拆成两句且不抢拍？

字幕断句要同时考虑语义和声音停顿。用一段六秒的讲解练习切点选择。

## 练习材料

```text
00:00:02,000 --> 00:00:08,000
先把滤纸打湿，再沿杯壁缓慢注水。
停顿：4.3 秒到 4.6 秒。
```

## 准备样本

在波形里定位“湿”的尾音和“再”的起音，记录为 4.3 和 4.6。先不按字数平分。

## 执行对照

第一条从 2.0 秒到 4.3 秒，第二条从 4.6 秒到 8.0 秒。分别试听前后半秒并检查字幕起止顺序。

## 判读结果

两条间隔 0.3 秒，第二句保留“缓慢注水”整个动作。若第一条太短，先精简口头语，再微调切点。

[deepseek-asr](../models/deepseek-asr.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=subtitle-split&utm_term=tutorial)
