[自测题库](practice.md) / 表格 OCR 与图表判读

# 双轴图的单位怎么选

## 题目

```text
左轴销量 0–100，右轴利润率 0–20%。折线对应右轴，点在轴高一半处。利润率多少？
```

## 参考答案

```text
10%
```

**常见误答**

```text
50%
```

先从图例选择右轴，再把线性高度 0.5 乘以右轴跨度 20 个百分点。

## 如何复测

先把题面中的表格或图例排成一张小图，遮住答案后上传给支持图片输入的模型。要求它先转录表头、单位和原值，再计算；文本题面也可单独验证推理。

[下一题：堆叠柱顶部读数是分段值吗](case-chart-stack.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-chart-dual&utm_term=case-md)

## 配套工具

- [Gemini 多模态示例](https://modb-api.github.io/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
