[模型指南](../README.md) / [语音合成与转写](../README.md#audio)

# deepseek-tts：多语种语音合成

DeepSeek TTS 把文字转换为音频，适合普通话、粤语与英语播报。与 ASR 的输入输出方向相反。

[在 ModbAPI 核对 deepseek-tts 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

让同一段双语站名播报使用不同音色，检查英文重音、粤语地名和句末停顿。

## API 接入信息

模型 ID：`deepseek-tts`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 语音合成与转写 |
| 输入 | 文本 |
| 输出 | 音频 |

接口路径：

- `/v1/tools/tts`

**相关条目**：[deepseek-asr](deepseek-asr.md) · [gemini-3.1-flash-tts-preview](gemini-3.1-flash-tts-preview.md) · [qwen3-tts-flash](qwen3-tts-flash.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/tts)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
