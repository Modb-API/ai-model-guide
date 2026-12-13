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

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-version&utm_term=tutorial)
