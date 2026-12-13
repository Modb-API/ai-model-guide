[返回模型指南](../README.md)

# Gemini Flash 与 Kimi：图表问答如何识别误读？

图表问题容易把单位、图例和坐标轴混为一谈。给出一个可人工计算的基准图。

## 准备样本

画两条折线，纵轴标“千件”，三月蓝线为 12、橙线为 9。另做一版交换图例颜色但不交换数值。

## 执行对照

分别询问蓝线读数、差值换算为件数、各系列名称。要求指出单位来源，分两次独立会话提交。

## 判读结果

第一张差值应为 3000 件。若颜色交换后仍回答相同系列名，检查是否依赖了默认配色而没有读取图例。

[gemini-3.7-flash](../models/gemini-3.7-flash.md) · [kimi-k3.1-pro](../models/kimi-k3.1-pro.md)

## 配套工具

- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-chart&utm_term=tutorial)
