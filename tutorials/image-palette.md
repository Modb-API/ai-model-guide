[返回模型指南](../README.md)

# 同系列三张插画如何控制配色漂移？

一组图标需要看起来属于同一套设计。把配色要求转为能抽样检查的色块。

## 练习材料

```text
平涂图标：茶杯、书本、台灯。背景 #F5F1E8，主色 #246B65，点缀 #EAA44A。
```

## 准备样本

将三个物件分别填入同一份提示，要求无渐变，并准备标准色卡。导出时统一画布和色彩空间。

## 执行对照

在各图主色区域内部取三个点，避开边缘，用中位数比较各颜色通道。练习约定每通道允许相差 10。

## 判读结果

主色目标为 36、107、101。若采样为 36、123、101，绿色偏差为 16，超出允许范围；需要精确品牌色时用设计软件统一替换色块。

[gpt-image-2.6-sunburst](../models/gpt-image-2.6-sunburst.md) · [gemini-3.1-flash-image](../models/gemini-3.1-flash-image.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-palette&utm_term=tutorial)
