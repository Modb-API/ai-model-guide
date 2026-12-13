[返回模型指南](../README.md)

# 局部换色后如何检查未编辑区域？

修改一块坐垫却连木纹都变了。给编辑任务划定允许变化的范围，再用原图验收。

## 练习材料

```text
只将椅面蓝色布料改为橄榄绿，保留扶手、椅腿、墙面和原构图。
```

## 准备样本

自制一张椅子参考图，给椅面画遮罩，另存两块木纹作为对照。先确认所选路径可接收参考图。

## 执行对照

将结果和原图等尺寸对齐，在图层差值模式下暂时隐藏椅面及窄边缘。观察木纹、接缝与背景线条。

## 判读结果

只改布料时，椅腿轮廓不应出现双影。整图偏移先配准；局部纹理被重画则仅合成通过检查的椅面区域。

[nano-banana-2](../models/nano-banana-2.md) · [gpt-image-2.6](../models/gpt-image-2.6.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-mask&utm_term=tutorial)
