[模型指南](../README.md) / [语音合成与转写](../README.md#audio)

# deepseek-asr：录音转文字

DeepSeek ASR 用于将录音转成文字。目录提及 PCM WAV 与 Ogg Opus，接入时应核对音频编码。

[在 ModbAPI 核对 deepseek-asr 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

转写一段含中英文项目名的例会录音，对照人工稿检查专名、数字和断句。

## API 接入信息

模型 ID：`deepseek-asr`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 语音合成与转写 |

接口路径：

- `/v1/tools/asr`

**相关条目**：[deepseek-tts](deepseek-tts.md) · [gemini-3.1-flash-tts-preview](gemini-3.1-flash-tts-preview.md) · [qwen3-tts-flash](qwen3-tts-flash.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/asr)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
