[自测题库](practice.md) / 表格 OCR 与图表判读

# 百分比和百分点怎么区分

## 题目

```text
图中转化率从 4% 到 6%。增加了几个百分点？
```

## 参考答案

```text
2 个百分点
```

**常见误答**

```text
50 个百分点
```

百分数相减得到百分点。50% 是相对原始 4% 的增长率，回答的单位不同。

## 如何复测

先把题面中的表格或图例排成一张小图，遮住答案后上传给支持图片输入的模型。要求它先转录表头、单位和原值，再计算；文本题面也可单独验证推理。

[下一题：对数坐标的中点是多少](case-chart-log.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-chart-points&utm_term=case-md)

## 配套工具

- [Gemini 多模态示例](https://modb-api.github.io/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
