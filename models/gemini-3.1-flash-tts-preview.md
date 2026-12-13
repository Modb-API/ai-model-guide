[模型指南](../README.md) / [语音合成与转写](../README.md#audio)

# gemini-3.1-flash-tts-preview：旁白合成

Gemini 3.1 Flash TTS Preview 是语音生成预览标识。它与普通 Flash 的文本输出用途不同。

[在 ModbAPI 核对 gemini-3.1-flash-tts-preview 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.1-flash-tts-preview&utm_term=markdown) · 历史记录

## 怎么试用？

用同一段展馆介绍试听两种不同节奏，比较专有名词读音和句间停顿。

## API 接入信息

模型 ID：`gemini-3.1-flash-tts-preview`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 语音合成与转写 |
| 输入 | 文本 |
| 输出 | 音频 |

接口路径：

- `/v1beta/models/gemini-3.1-flash-tts-preview:generateContent`

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：gemini-3.1-flash-tts-preview。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。



**相关条目**：[deepseek-tts](deepseek-tts.md) · [deepseek-asr](deepseek-asr.md) · [gemini-3.1-flash-image-preview](gemini-3.1-flash-image-preview.md)


## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
