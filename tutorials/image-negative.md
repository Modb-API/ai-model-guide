[返回模型指南](../README.md)

# 给海报留出真正能排字的空白区

大面积浅色不一定适合排字。用一块固定的标题框同时检查纹理、物体和文字可读性。

## 练习材料

```text
竖版书店海报，书堆在下半部，顶部三分之一为平整浅米色墙面，不生成文字。
```

## 准备样本

建一个 900×1200 的版面，在顶部 400 像素内放两行真实标题，先隐藏文字层，只生成背景。

## 执行对照

把同一文字层叠到候选图上，缩小为 225×300 的预览。逐张找出穿过笔画的书脊、灯线和阴影。

## 判读结果

两行都能清楚读出、没有物件穿字即可保留。若标题必须挪动才可读，先降低背景细节，保持标题框位置不变。

[gemini-3-pro-image](../models/gemini-3-pro-image.md) · [nano-banana-pro](../models/nano-banana-pro.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-negative&utm_term=tutorial)
