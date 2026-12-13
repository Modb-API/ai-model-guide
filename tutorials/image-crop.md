[返回模型指南](../README.md)

# 一张横幅兼容方形封面，主体应该放在哪？

先用目标裁切框约束布局，再生成素材。用原图坐标检查裁成方形后商品是否完整。

[English](en-image-crop.md)

## 练习材料

```text
1600×900 横幅。白底蓝色水壶，壶把朝右；主体完整落在中央 800 像素宽区域。
```

## 准备样本

在设计稿画出居中 900×900 方框，左右边界分别是 350 和 1250。把壶嘴、壶把、阴影都纳入检查。

## 执行对照

按相同提示生成候选，统一到目标画布后仅做中心裁切，不允许移动主体。比较横图和方图的最小边距。

## 判读结果

主体若位于 x=400 至 1200，两侧各剩 50 像素。若壶把出框，先缩小主体占比，再考虑单独制作方图。

[nano-banana-2.1](../models/nano-banana-2.1.md) · [gpt-image-2.6](../models/gpt-image-2.6.md)

## 配套工具

- [图片尺寸与比例计算器](https://kit.modbapi.com/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-crop&utm_term=tutorial)
