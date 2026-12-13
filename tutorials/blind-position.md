[返回模型指南](../README.md)

# 盲评怎样发现评审偏爱第一个答案？

同一对候选交换位置后重评，把“更喜欢左边”和“更喜欢某个版本”分开计数。

## 练习材料

```text
任务：把“明天上午十点开始”缩短。
甲：明早十点开始。乙：明天十点。
```

## 准备样本

先规定必须保留上午和开始动作。把两份文案匿名编号，第一轮甲在左，第二轮乙在左，分开评阅。

## 执行对照

将左右票还原成原始编号。对连续选左的记录标记为顺序敏感，要求评审给出缺失信息后再裁决。

## 判读结果

按约束应选甲。两次都选左意味着胜者改变，不能给甲记两胜；增加更多题对后再判断是否存在系统偏好。

[claude-opus-5](../models/claude-opus-5.md) · [glm-5.4](../models/glm-5.4.md)

## 配套工具

- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [AI API · 成本计算器](https://modb-api.github.io/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=blind-position&utm_term=tutorial)
