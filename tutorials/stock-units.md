[返回模型指南](../README.md)

# 库存汇总前怎样统一箱、包和件？

同名商品换了包装，直接把箱数相加会错。先将换算依据绑定到批次，再交给程序求和。

## 练习材料

```text
A 批：2 箱，每箱 6 包，每包 4 件。
B 批：3 包，每包 5 件。另有 2 散件。
```

## 准备样本

设计批次、箱数、每箱包数、包数、每包件数、散件六列。让模型为每批写出带单位的算式。

## 执行对照

把两条算式分别录入表格，用件作为合计单位。删除 B 批每包规格再运行，检查是否借用了 A 批规格。

## 判读结果

完整样本是 48＋15＋2＝65 件。缺规格时只确认 50 件和 3 包待换算，不要将待换算部分视作零。

[deepseek-v4.1-flash](../models/deepseek-v4.1-flash.md) · [glm-5.3](../models/glm-5.3.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=stock-units&utm_term=tutorial)
