[自测题库](practice.md) / 图片尺寸、裁切与交付

# 竖图完整装入横向画布

## 题目

```text
800×1200 图片等比放入 1200×900，允许补边。实际图像尺寸？
```

## 参考答案

```text
600×900
```

**常见误答**

```text
1200×1800
```

宽高缩放系数分别为 1.5 和 0.75，取小值保证完整。左右各余 300 像素。

## 如何复测

先标出原图尺寸和交付画幅，再判断是等比缩放、裁切还是补边。把参考答案作为导出检查项，检查主体边缘和目标像素数。

[下一题：铺满背景时会裁哪一边](case-img-cover.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-img-fit&utm_term=case-md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
