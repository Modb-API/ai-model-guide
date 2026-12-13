[返回模型指南](../README.md)

# 示意图方向题：旋转页面后怎样辨认东门？

以指北箭头为基准测试空间判断，避免模型直接把屏幕右侧当成东。

## 练习材料

```text
方形场地中央放圆点。上方 A、右 B、下 C、左 D；北箭头指上。
```

## 准备样本

用绘图工具制作带字母的场地图。复制后顺时针旋转整张图 90 度，确保箭头和字母一起转。

## 执行对照

两图都问“东门代号是什么，位于画面哪侧”。要求先写北箭头朝向，再顺时针转四分之一圈找东。

## 判读结果

原图东门 B 在右，旋转后 B 在下。若第二张仍答右，检查模型是否读到箭头，再单独裁出方向标验证。

[gemini-3.7-flash](../models/gemini-3.7-flash.md) · [deepseek-flash](../models/deepseek-flash.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-map&utm_term=tutorial)
