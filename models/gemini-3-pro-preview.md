[模型指南](../README.md) / [图文与视频理解](../README.md#vision)

# gemini-3-pro-preview：复杂材料预览

Gemini 3 Pro Preview 适合试验跨材料推理，需与名称中包含 Image 的图像生成路由区分。

[在 ModbAPI 核对 gemini-3-pro-preview 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-pro-preview&utm_term=markdown) · 历史记录

## 怎么试用？

给两页产品规格和一张对比图，标出描述矛盾处，核对每项是否指向正确型号。

## API 接入信息

模型 ID：`gemini-3-pro-preview`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 图文与视频理解 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 文本 |

接口路径：

- `/v1beta/models/gemini-3-pro-preview:generateContent`

## 如何接入和核算费用？

2026-12-19 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：gemini-3-pro-preview。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。

[柱状图纵轴从 90 开始，怎样避免夸大差距？](../tutorials/vision-axis.md) · [两版界面找差异，如何过滤整页位移？](../tutorials/vision-overlay.md)

**相关条目**：[glm-5.3-flash](glm-5.3-flash.md) · [kimi-k3.1-pro](kimi-k3.1-pro.md) · [deepseek-flash](deepseek-flash.md)


## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://kit.modbapi.com/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[目录数据](../data/models.json) · 2026-12-19

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
