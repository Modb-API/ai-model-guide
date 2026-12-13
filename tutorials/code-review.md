[返回模型指南](../README.md)

# Codex Auto Review 和 Kimi Code：如何验收审查意见？

审查意见的价值取决于能否定位真实回归。准备只有一个已知错误的小改动，比比较评论数量更有效。

## 准备样本

把排序中的小于号改成小于等于，让相同分数的顺序发生变化。保留原始单测，准备一个包含重复分数的隐藏用例。

## 执行对照

向两条路线提供相同变更和稳定排序要求，请它们指出触发条件并写出失败用例。手动检查后在隔离项目验证。

## 判读结果

只有能在修改后失败、修复后通过的用例才算命中。把风格建议和错误指控单独统计。

[codex-auto-review](../models/codex-auto-review.md) · [kimi-k2.7-code](../models/kimi-k2.7-code.md)

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-review&utm_term=tutorial)
