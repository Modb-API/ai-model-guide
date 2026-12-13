[模型指南](../README.md) / [语音合成与转写](../README.md#audio)

# deepseek-tts：多语种语音合成

DeepSeek TTS 把文字转换为音频，适合普通话、粤语与英语播报。与 ASR 的输入输出方向相反。

[在 ModbAPI 核对 deepseek-tts 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-tts&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/deepseek-tts?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-tts&utm_term=markdown)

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

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search、deepseek-tts

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：deepseek-tts。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。

[DeepSeek ASR 与 TTS：怎样验证数字读音？](../tutorials/asr-tts.md) · [中文旁白怎样用停顿区分标题和正文？](../tutorials/audio-pauses.md) · [多音字旁白怎样建立发音验收表？](../tutorials/audio-name.md)

**相关条目**：[deepseek-asr](deepseek-asr.md) · [deepseek-fetch](deepseek-fetch.md) · [deepseek-flash](deepseek-flash.md)


## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/tts)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
