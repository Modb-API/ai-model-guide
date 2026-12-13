[模型指南](../README.md) / [图文与视频理解](../README.md#vision)

# kimi-k3.1-pro：图文研究与代码

Kimi K3.1 Pro 可联合分析长文档与图片或视频，适合从研究材料提炼可验证的实现步骤。

[在 ModbAPI 核对 kimi-k3.1-pro 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3.1-pro&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/kimi-k3-1-pro?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3.1-pro&utm_term=markdown)

## 怎么试用？

根据实验图表与方法说明还原数据处理流程，逐项标注哪些步骤缺少参数。

## API 接入信息

模型 ID：`kimi-k3.1-pro`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图文与视频理解 |
| 输入 | 文本、图片、视频 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、openai-response、openai-response-compact、anthropic、gemini、openai-alpha-search

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/chat/completions \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "kimi-k3.1-pro",
  "messages": [
    {
      "role": "user",
      "content": "为下面的任务列出三条可核验的验收标准，不要假设已获得附件：根据实验图表与方法说明还原数据处理流程，逐项标注哪些步骤缺少参数。"
    }
  ]
}'
```

此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。

[Gemini Flash 与 Kimi：图表问答如何识别误读？](../tutorials/vision-chart.md) · [柱状图纵轴从 90 开始，怎样避免夸大差距？](../tutorials/vision-axis.md) · [规格表脚注怎样绑定到正确的型号？](../tutorials/ocr-footnote.md) · [折线图颜色相近时怎样核对图例归属？](../tutorials/vision-legend.md)

**相关条目**：[gemini-3.1-pro-preview](gemini-3.1-pro-preview.md) · [deepseek-v4.1-flash-1017](deepseek-v4.1-flash-1017.md) · [gemini-3-pro-preview](gemini-3-pro-preview.md)


## 配套工具

- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://platform.kimi.com/docs/pricing/chat)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
