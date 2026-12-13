[返回模型指南](../README.md)

# 标签 OCR 怎样保住前导零和字母 O？

编号不能按普通数字清洗。用两个只差一位的样品检查识别和导出是否都保留了原字形。

## 练习材料

```text
标签一：R-00108
标签二：R-00O08
允许大写字母与数字混排。
```

## 准备样本

用同一字体印出两张标签，并留存文字底稿。先裁出编号区域，要求按原字符返回文本，不做自动纠错。

## 执行对照

逐位对照底稿，另存为字符串后再导入。换成能明显区分零和 O 的字体复测，比较出错位置。

## 判读结果

两条编号必须不同。若识别时已经相同，回看原图；若导出后才合并，检查是否把字母 O 全局替换成 0。

[deepseek-ocr](../models/deepseek-ocr.md) · [glm-5.3-flash](../models/glm-5.3-flash.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=ocr-zeros&utm_term=tutorial)
