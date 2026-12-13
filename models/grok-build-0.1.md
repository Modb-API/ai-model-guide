[模型指南](../README.md) / [编程与代码审查](../README.md#code)

# grok-build-0.1：构建错误定位

Grok Build 0.1 是带版本的开发辅助标识，可从构建日志中找出最早出现的有效错误。

[在 ModbAPI 核对 grok-build-0.1 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

给一份含连锁报错的编译日志，定位首个缺失依赖，检查建议是否只修改相关配置。

## API 接入信息

模型 ID：`grok-build-0.1`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 编程与代码审查 |
| 输入 | 文本 |
| 输出 | 文本 |

接口路径：

- `/v1/chat/completions`

**相关条目**：[grok-build](grok-build.md) · [doubao-seed-2.0-code](doubao-seed-2.0-code.md) · [GLM-5.0](glm-5.0.md)

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
