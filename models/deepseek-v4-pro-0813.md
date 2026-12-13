[模型指南](../README.md) / [对话与推理](../README.md#chat)

# deepseek-v4-pro-0813：固定版本回归

DeepSeek V4 Pro 0813 是带版本后缀的推理标识，适合与不带后缀的路由对照测试结构化输出。

[在 ModbAPI 核对 deepseek-v4-pro-0813 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4-pro-0813&utm_term=markdown) · 历史记录

## 怎么试用？

让两个标识从合同节选提取金额、期限、缺失字段，对比 JSON 类型、空值和原文引句。

## API 接入信息

模型 ID：`deepseek-v4-pro-0813`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 对话与推理 |

接口路径：

快照未注明路径，请先确认接入协议。

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：deepseek-v4-pro-0813。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。



**相关条目**：[deepseek-v4-pro](deepseek-v4-pro.md) · [deepseek-v4.1-flash](deepseek-v4.1-flash.md) · [doubao-seed-2-1-pro-260628](doubao-seed-2-1-pro-260628.md)


## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
