[返回模型指南](../README.md)

# 逐条比较两版活动规则，找出真正的改动

条款换序会让逐行差异充满噪声。按业务条件对齐，再用临界值验证解释。

## 练习材料

```text
旧：满 100 免运；限华东。
新：仅华东；超过 100 免运；预售除外。
```

## 准备样本

先提取地区、金额关系符、门槛和例外。要求模型给每个字段附上新旧原句，把同义改写标为未变。

## 执行对照

列三张华东测试单：普通 100、普通 101、预售 101。让模型分别按两版判断是否免运，再对照字段表。

## 判读结果

三单结果依次为是转否、是转是、是转否。若第一单没变，检查“满”和“超过”是否都被转成了大于等于。

[claude-opus-4-7](../models/claude-opus-4-7.md) · [gpt-6-sol](../models/gpt-6-sol.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=policy-diff&utm_term=tutorial)
