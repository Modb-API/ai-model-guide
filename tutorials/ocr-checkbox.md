[返回模型指南](../README.md)

# 复选框识别：勾选、未选和看不清怎样分开？

模糊的选框不能默认为未勾选。用一张自制表单测试模型能否主动保留不确定状态。

## 练习材料

```text
配送 ☑ 到店　☐ 快递　■ 自提
最后一个框用不透明色块盖住。
```

## 准备样本

用三种状态做人工标注，遮挡只覆盖方框，不盖住选项名称。将表单导出一份原图和一份缩小图。

## 执行对照

请模型逐项返回名称、状态和可见依据。再交换前两项位置，检查是否按位置猜测默认选项。

## 判读结果

到店已选，快递未选，自提未知。若色块被解释成勾选，补充“看不到框内标记时不得推断”并保留局部截图。

[glm-5.3-flash](../models/glm-5.3-flash.md) · [gemini-3.5-flash](../models/gemini-3.5-flash.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=ocr-checkbox&utm_term=tutorial)
