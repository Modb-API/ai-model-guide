[返回模型指南](../README.md)

# 规格表脚注怎样绑定到正确的型号？

表尾的小字可能改变一行的含义。用星号模拟限定条件，检查转成问答后有没有扩散到其他行。

## 练习材料

```text
A 款 8 小时*
B 款 10 小时
* 仅在省电模式下测得。
```

## 准备样本

制作一张表格图片，把脚注放在下方，型号和时长保留在同一行。让模型先抄录带符号的原始值。

## 执行对照

分别为 A 和 B 输出时长、索引符号、测试条件。再把星号移到 B 行，检查条件是否随符号移动。

## 判读结果

原图 A 有省电限定，B 的测试条件未知。若两行都附上脚注，将脚注表与数据行分开识别，再按符号关联。

[deepseek-ocr](../models/deepseek-ocr.md) · [kimi-k3.1-pro](../models/kimi-k3.1-pro.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=ocr-footnote&utm_term=tutorial)
