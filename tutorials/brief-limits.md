[返回模型指南](../README.md)

# 把一份周报改成两种长度，保留统计口径

短标题最容易丢掉范围限制。先列出不可删的事实，再决定哪些内容留给正文。

## 练习材料

```text
仅试点 3 店：本周退货 8 单，上周 10 单。新包装周三启用，原因未核实。
```

## 准备样本

将试点范围、本周数、上周数标为必留信息。分别要求一条不超过 24 字的标题和一段含时间线的简报。

## 执行对照

让另一位读者只看标题回答“覆盖几店、少了几单”，再看简报判断能否归因。字符数含数字与标点。

## 判读结果

标题可写“试点3店周退货由10单降至8单”。简报可提包装启用时间，不能写成包装带来下降；超长先删修饰语。

[claude-fable-5-2](../models/claude-fable-5-2.md) · [gemini-4-hydrogen](../models/gemini-4-hydrogen.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=brief-limits&utm_term=tutorial)
