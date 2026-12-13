[返回模型指南](../README.md)

# DeepSeek Search 与 Fetch：从搜索结果到原文核验

搜索结果用于发现候选来源，正文用于确认结论。摘要可能省略例外条件。

## 准备样本

选一个有发布日期和修订日期的公开公告，用完整标题和发布机构搜索，保留原始链接。

## 执行对照

用 Fetch 读取发布方页面，定位日期、适用范围和例外条款。页面缺失或只返回导航时，记录无法核实。

## 判读结果

将结论与原文段落逐条关联。若新版公告覆盖旧版，展示两者日期，避免把旧摘要当作现行规则。

[deepseek-search](../models/deepseek-search.md) · [deepseek-fetch](../models/deepseek-fetch.md)

## 配套工具

- [DeepSeek 任务验收台](https://modb-api.github.io/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
- [向量存储与费用计算器](https://modb-api.github.io/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-search&utm_term=tutorial)
