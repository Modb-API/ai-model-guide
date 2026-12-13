[返回模型指南](../README.md)

# Claude Sonnet 和 Opus：发布说明怎么验收？

面向用户的发布说明需要区分破坏性变更和可选增强。过度解释会掩盖关键迁移步骤。

## 准备样本

准备三项修改：删除旧字段、新增可选字段、修正文案。要求按“必须操作、可选操作、无操作”输出。

## 执行对照

盲审时记录是否指出旧字段替代项、是否编造截止日、是否错误要求所有人迁移。

## 判读结果

漏报破坏性改动直接判失败。其余输出按编辑耗时计分，比较达到发布标准所需的人工时间。

[claude-sonnet-4-6](../models/claude-sonnet-4-6.md) · [claude-opus-4-6](../models/claude-opus-4-6.md)

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-reviews&utm_term=tutorial)
