[返回模型指南](../README.md)

# 把带逗号和引号的地址导出为 CSV

表格看起来对齐，导入后却多一列。用两行特殊字符定位是模型漏转义还是读取方法错了。

## 练习材料

```text
列：id,address
001 的地址是 East, Block A
002 的地址是 Room "B"
```

## 准备样本

要求输出纯 CSV，保留编号前导零，不加说明。先写下预期两行数据、每行两列，再保存为 UTF-8 文本。

## 执行对照

用 Python 的 csv.reader 读取文件，将结果转成列表检查列数；再用 csv.writer 写回并重新读取，按字段比较。

## 判读结果

首条地址整体加双引号，第二条写成 "Room ""B"""。若原始文件正确而表格显示 1，导入时把编号列设为文本。

[gpt-5.6-sol](../models/gpt-5.6-sol.md) · [claude-haiku-4-5](../models/claude-haiku-4-5.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=csv-address&utm_term=tutorial)
