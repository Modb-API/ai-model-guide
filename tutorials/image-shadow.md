[返回模型指南](../README.md)

# 合成商品图如何检查接触阴影和悬浮感？

商品像浮在桌面上时，先检查底部与阴影之间有没有亮缝，再判断光照方向。

## 练习材料

```text
白色圆柱罐放在木桌上，左上方单一柔光，底座贴桌，投影向右后方延伸。
```

## 准备样本

固定视角和背景，准备一版不描述接触位置的提示作为对照。将两张图缩放到罐体等高。

## 执行对照

放大底座沿边查看最暗处，再缩小看投影方向。给亮缝、双重阴影、底座变形分别做记录。

## 判读结果

合格图底座接触处连续、远端阴影渐淡。若出现亮缝，局部修复底座周边，避免整图重绘改变罐身比例。

[grok-imagine-image-quality](../models/grok-imagine-image-quality.md) · [gpt-image-2.6-flare](../models/gpt-image-2.6-flare.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-shadow&utm_term=tutorial)
