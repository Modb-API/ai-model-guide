[返回模型指南](../README.md)

# Claude Opus 4.5：短 ID 和日期版怎样对照？

同一系列可能同时出现短名和日期标识。需要复盘时，仅记录客户端展示名不够。

## 准备样本

把一份含五条修订意见的合同片段去敏，先人工写下新增、删去、保留的内容。

## 执行对照

用相同协议和输出上限分别请求，保存日期、完整请求 ID、响应中的模型字段与答案。只保留脱敏材料。

## 判读结果

对照五条意见逐一计分。若两个名称都能用但输出不同，先重复同一 ID 估算随机波动，再判断差异。

[claude-opus-4-5](../models/claude-opus-4-5.md) · [claude-opus-4-5-20251101](../models/claude-opus-4-5-20251101.md)

## 配套工具

- [上下文余量计算器](https://modb-api.github.io/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-version&utm_term=tutorial)
