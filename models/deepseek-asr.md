[模型指南](../README.md) / [语音合成与转写](../README.md#audio)

# deepseek-asr：录音转文字

DeepSeek ASR 用于将录音转成文字。目录提及 PCM WAV 与 Ogg Opus，接入时应核对音频编码。

[在 ModbAPI 核对 deepseek-asr 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-asr&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/deepseek-asr?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-asr&utm_term=markdown)

## 怎么试用？

转写一段含中英文项目名的例会录音，对照人工稿检查专名、数字和断句。

## API 接入信息

模型 ID：`deepseek-asr`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 语音合成与转写 |

接口路径：

- `/v1/tools/asr`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search、deepseek-asr

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：deepseek-asr。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。

[DeepSeek ASR 与 TTS：怎样验证数字读音？](../tutorials/asr-tts.md) · [语音转写怎样手算词错误率？](../tutorials/audio-wer.md) · [双人访谈转写怎样检查说话人归属？](../tutorials/audio-speakers.md) · [字幕开头同步、结尾慢了两秒，怎样校正？](../tutorials/subtitle-drift.md) · [一条长字幕怎样拆成两句且不抢拍？](../tutorials/subtitle-split.md)

**相关条目**：[deepseek-tts](deepseek-tts.md) · [deepseek-fetch](deepseek-fetch.md) · [deepseek-flash](deepseek-flash.md)


## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://api-docs.deepseek.com/zh-cn/guides/asr)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
