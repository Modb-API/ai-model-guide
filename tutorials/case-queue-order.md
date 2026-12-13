[自测题库](practice.md) / 多步推理与约束检查

# 依赖关系如何确定执行顺序

## 题目

```text
清洗要晚于导入，发布要晚于校验，校验依赖清洗。四步串行，第二步是什么？
```

## 参考答案

```text
清洗
```

**常见误答**

```text
校验
```

连成导入 → 清洗 → 校验 → 发布。只有完成清洗才具备校验条件，不能直接按叙述顺序排。

## 如何复测

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

[下一题：排班交集有多长](case-shift-cover.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-queue-order&utm_term=case-md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
