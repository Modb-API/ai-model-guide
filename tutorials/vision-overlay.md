[返回模型指南](../README.md)

# 两版界面找差异，如何过滤整页位移？

导航条高度变化会让整页看起来都变了。先对齐固定参照，再找真正改变的内容。

## 练习材料

```text
A：标题 y=40，按钮 y=180，文字“保存”。
B：标题 y=52，按钮 y=192，文字“保存草稿”。
```

## 准备样本

制作两张等宽线框图，保留相同左边距。让模型记录标题与按钮的位置及按钮文字。

## 执行对照

计算按钮相对标题的距离，再把 B 上移 12 像素叠加。分别列出整体平移、相对布局和文案差异。

## 判读结果

两版相对距离都是 140 像素，按钮文字改变。若报告按钮独立下移，要求写出所用参照物再比较。

[gemini-3-pro-preview](../models/gemini-3-pro-preview.md) · [deepseek-v4.1-flash-1017](../models/deepseek-v4.1-flash-1017.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-overlay&utm_term=tutorial)
