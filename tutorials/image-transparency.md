[返回模型指南](../README.md)

# 白底抠图后怎样找出白边和假透明？

棋盘格可能只是画进了背景。用深浅两块底板检查导出的素材是否真的能叠放。

## 练习材料

```text
白色搪瓷杯，杯把有孔，纯白背景；目标是可放在深色页面上的独立杯子素材。
```

## 准备样本

先准备图像，使用编辑器去背景，导出带透明通道的 PNG。保留杯身白色高光，不全局删除白色。

## 执行对照

分别在深蓝和浅黄底上叠放，检查四角、杯把孔和高光。放大边缘后再回到实际使用尺寸。

## 判读结果

四角和孔内应随底色变化，高光保持白色。若边缘有白环，仅处理边缘混色；若棋盘格不变，需要重新建立透明蒙版。

[gemini-3.1-flash-image](../models/gemini-3.1-flash-image.md) · [nano-banana-2](../models/nano-banana-2.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-transparency&utm_term=tutorial)
