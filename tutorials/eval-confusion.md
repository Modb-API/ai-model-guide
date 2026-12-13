[返回模型指南](../README.md)

# 工单分类准确率很高，为什么仍漏掉大半急件？

类别不均衡时，整体正确率会遮住少数类错误。用一张小表同时计算找得全不全和找得准不准。

## 练习材料

```text
100 单中 10 单紧急。模型标出 5 单紧急，其中 4 单属实。
```

## 准备样本

把标记结果与人工标签交叉，先填正确标急 4、误标 1，再用真实急件总量补出漏标数。

## 执行对照

计算已标急件中的正确比例和所有真实急件中的检出比例。与全部判普通的基线比较。

## 判读结果

误标 1、漏标 6，精确率 80%、召回率 40%、准确率 93%。若业务更怕漏件，先复查那 6 单的共同措辞。

[glm-5.3](../models/glm-5.3.md) · [deepseek-v4.1-flash](../models/deepseek-v4.1-flash.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=eval-confusion&utm_term=tutorial)
