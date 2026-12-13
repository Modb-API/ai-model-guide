[返回模型指南](../README.md)

# 同一问题连续运行三次，怎样统计稳定性？

多数答对和每次都对是不同目标。按题保留每次结果，可以找出偶尔失败的样本。

## 练习材料

```text
甲：对、对、对；乙：对、错、对；丙：错、错、错；丁：错、对、对。
```

## 准备样本

固定输入与判定口径，每题占一行，每次执行占一列。为四题分别填写通过次数和是否出现结果变化。

## 执行对照

计算单次总体通过率、三次多数通过的题目占比、三次全过的题目占比。再筛出结果始终一致的题。

## 判读结果

总体 7/12，多数通过 3/4，全过 1/4。甲和丙都稳定，但丙稳定答错；若只追求一致性会误判丙。

[gemini-4-carbon-high](../models/gemini-4-carbon-high.md) · [glm-5.4](../models/glm-5.4.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=eval-repeat&utm_term=tutorial)
