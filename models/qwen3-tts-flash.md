[模型指南](../README.md) / [语音合成与转写](../README.md#audio)

# qwen3-tts-flash：多语言播报

Qwen3 TTS Flash 用于文本转语音。短通知中的地名、数字和中英文切换适合作为试听样本。

[在 ModbAPI 核对 qwen3-tts-flash 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3-tts-flash&utm_term=markdown) · 历史记录

## 怎么试用？

合成“G12 次列车将在 15:05 开始检票”，核对字母、时间和停顿是否自然。

## API 接入信息

模型 ID：`qwen3-tts-flash`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 语音合成与转写 |

接口路径：

- `/v1/audio/speech`

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：qwen3-tts-flash。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。



**相关条目**：[deepseek-tts](deepseek-tts.md) · [deepseek-asr](deepseek-asr.md) · [deepseek-flash](deepseek-flash.md)


## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
