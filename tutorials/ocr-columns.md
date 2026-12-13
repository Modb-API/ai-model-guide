[返回模型指南](../README.md)

# 双栏扫描件如何恢复正确阅读顺序？

横着逐行识别可能把两篇短文拼在一起。用人工排版的四句话检查版面顺序。

## 练习材料

```text
左栏上：甲先浸泡。左栏下：甲再蒸煮。
右栏上：乙先晾干。右栏下：乙再装袋。
```

## 准备样本

在空白页放两个文本框，让两栏第一行高度相同。导出图片，要求模型按段输出并给出所属列。

## 执行对照

先识别整页，再沿中缝分两张图依次识别。用甲乙标签比较整页结果和分栏拼接的顺序。

## 判读结果

预期为甲、甲、乙、乙。若得到交替顺序，先分列再在列内从上到下排序；跨栏标题单独保留一次。

[deepseek-ocr](../models/deepseek-ocr.md) · [gemini-3.7-flash](../models/gemini-3.7-flash.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=ocr-columns&utm_term=tutorial)
