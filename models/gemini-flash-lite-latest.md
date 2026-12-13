[模型指南](../README.md) / [对话与推理](../README.md#chat)

# gemini-flash-lite-latest：滚动别名监测

Gemini Flash Lite Latest 是可变别名。对输出格式敏感的业务应保留一组固定样本，便于发现映射变化。

[在 ModbAPI 核对 gemini-flash-lite-latest 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-flash-lite-latest&utm_term=markdown) · 历史记录

## 怎么试用？

定期用相同的五条评论生成情感标签，比较标签集合、额外说明和返回格式。

## API 接入信息

模型 ID：`gemini-flash-lite-latest`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 文本 |

接口路径：

- `/v1beta/models/gemini-flash-lite-latest:generateContent`

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：gemini-flash-lite-latest。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。



**相关条目**：[gemini-3.6-flash](gemini-3.6-flash.md) · [gemini-3.8-flash](gemini-3.8-flash.md) · [gemini-3.8-flash-tiered](gemini-3.8-flash-tiered.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
