[返回模型指南](../README.md)

# 小尺寸图标怎样检查缩小后的辨识度？

大图中的把手、缺口和刻度缩小后可能糊成一团。用实际显示尺寸筛选形状。

## 练习材料

```text
一枚无文字计时器图标，圆形外框、顶部按钮、斜指针，纯色背景。
```

## 准备样本

生成一版带细刻度的图标和一版仅留三个特征的图标。统一边距，分别导出 64、32、16 像素版本。

## 执行对照

按原像素大小展示，隐藏文件名，让读者写下看见的物件和指针方向。记录从哪一档开始读错。

## 判读结果

若 32 像素能认出、16 像素像普通圆环，先加粗指针并拉开顶钮间隙；小图单独导出，不放大截图验收。

[gpt-image-2.6-flare](../models/gpt-image-2.6-flare.md) · [grok-imagine-image](../models/grok-imagine-image.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-icon&utm_term=tutorial)
