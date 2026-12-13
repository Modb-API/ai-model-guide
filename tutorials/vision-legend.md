[返回模型指南](../README.md)

# 折线图颜色相近时怎样核对图例归属？

曲线交叉之后，按上下位置追踪容易换线。用线型和端点标记为视觉问答提供第二条证据。

## 练习材料

```text
圆点实线 A：2、4、6。三角虚线 B：7、5、3。横轴为一至三月。
```

## 准备样本

用接近的蓝色绘制两条线，保留图例和标记。提问三月哪条线更高，要求写出端点形状。

## 执行对照

再导出灰度图重复提问，并把图例条目顺序互换。检查模型能否逐月抄回两条序列。

## 判读结果

三月圆点实线 A 为 6，比 B 高 3。若灰度图读错，增大标记并在曲线末端直接写系列名。

[gemini-3.7-flash](../models/gemini-3.7-flash.md) · [kimi-k3.1-pro](../models/kimi-k3.1-pro.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-legend&utm_term=tutorial)
