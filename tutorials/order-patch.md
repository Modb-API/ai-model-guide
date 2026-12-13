[返回模型指南](../README.md)

# 订单变更抽取：空值、清除和零怎样区分？

局部更新最怕把没提到的字段一起擦掉。给模型一张旧单和一句口头修改，检查真正落到表里的差异。

## 练习材料

```text
旧单：{"gift":2,"note":"敲门","floor":6}
新指令：赠品改为零，去掉备注。
```

## 准备样本

约定只输出变化字段，清除写 null，数量必须是整数。用旧单副本做演练，先不连接真实业务。

## 执行对照

让模型生成补丁，再逐键应用：null 删除，其余原样写入。第二次只说“去掉备注”，比较两次补丁的键集合。

## 判读结果

首轮应为 {"gift":0,"note":null}，应用后楼层仍为 6。若赠品仍是 2，检查合并代码是否按真假值跳过了 0。

[glm-5.3](../models/glm-5.3.md) · [deepseek-v4-pro](../models/deepseek-v4-pro.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=order-patch&utm_term=tutorial)
