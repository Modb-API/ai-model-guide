[返回模型指南](../README.md)

# MiniMax M3 和 M4：一万次请求的参考预算

用相同输入输出量比较参考价，才能区分单价变化和回答变长带来的成本。

## 准备样本

假设每次输入 2000、输出 500 Token，一万次合计输入 2000 万、输出 500 万。

## 执行对照

按 2026-12-13 目录每百万 Token 参考价计算，M3 为 20 × 0.3 + 5 × 1.2 = 12 美元；M4 为 20 × 0.8 + 5 × 3.1 = 31.5 美元。

## 判读结果

若输出翻倍，分别变成 18 与 47 美元。实际账单还需核对缓存、分组和阶梯；这些数字不代表实测用量。

[minimax-m3](../models/minimax-m3.md) · [minimax-m4](../models/minimax-m4.md)

## 配套工具

- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=minimax-budget&utm_term=tutorial)
