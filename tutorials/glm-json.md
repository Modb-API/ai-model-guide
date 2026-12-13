[返回模型指南](../README.md)

# GLM 5.2 和 5.3：结构化输出如何评分？

JSON 可解析只是第一关。字段类型或空值含义错误同样可能导致入库失败。

## 准备样本

约定编号是字符串，数量是整数，缺失的备注用 null。输入“编号 0007，数量三件”，不提供备注。

## 执行对照

先直接解析原始回答，不自动移除 Markdown 围栏。再校验键集合和字段类型，最后检查编号是否保留四位。

## 判读结果

单独记录首次通过和补救后通过。若自动重试才成功，把两次请求的时间与实际费用一起计入。

[glm-5.2](../models/glm-5.2.md) · [glm-5.3](../models/glm-5.3.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-json&utm_term=tutorial)
