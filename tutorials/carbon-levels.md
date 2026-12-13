[返回模型指南](../README.md)

# Gemini Carbon Low、Medium、High 怎么选？

档位是调用标识，不是已经测得的质量等级。先把任务拆成简单提取和多步推断两组。

## 准备样本

第一组从订单中提取件数与箱数，第二组根据退货和补发计算实际库存。为每道题准备标准 JSON。

## 执行对照

用三条路由分别作答，先校验 JSON，再比字段值。把格式错误、算术错误和缺字段分开记录。

## 判读结果

若简单题结果接近，按该组延迟和成本选型。复杂题单独决策，避免大量简单题掩盖推理错误。

[gemini-4-carbon-low](../models/gemini-4-carbon-low.md) · [gemini-4-carbon-medium](../models/gemini-4-carbon-medium.md) · [gemini-4-carbon-high](../models/gemini-4-carbon-high.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=carbon-levels&utm_term=tutorial)
