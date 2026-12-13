[返回模型指南](../README.md)

# 商品九宫格怎样统一视角与视觉尺寸？

相同画布并不保证商品看起来一样大。给目录补上基线和主体高度两条统一规则。

## 练习材料

```text
九个香氛瓶，单格 600×600。正面平视，瓶底 y=510，瓶身含盖高 420 像素。
```

## 准备样本

先为每个瓶子制作独立素材，标出瓶盖最高点与瓶底，忽略投影。选择轮廓清晰的一张做对齐参照。

## 执行对照

各图等比例缩放到目标高度，水平居中并对齐瓶底。在九宫格上画跨列辅助线，检查倾斜与透视。

## 判读结果

瓶盖应接近 y=90。若上下对齐而侧面宽度突变，先检查拍摄角度，不能靠压扁或拉宽商品来补齐。

[nano-banana-2.1](../models/nano-banana-2.1.md) · [gemini-3-pro-image](../models/gemini-3-pro-image.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-grid&utm_term=tutorial)
