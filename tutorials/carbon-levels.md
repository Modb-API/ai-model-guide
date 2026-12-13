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

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=carbon-levels&utm_term=tutorial)
