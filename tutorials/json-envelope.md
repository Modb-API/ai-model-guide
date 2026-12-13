[返回模型指南](../README.md)

# 模型返回代码围栏时，怎样安全提取 JSON 正文？

说明文字和字符串中的花括号容易干扰截取。先规定可接受的外层格式，再交给解析器判断。

## 练习材料

```text
~~~json
{"label":"A}B","count":0}
~~~
```

## 准备样本

准备纯对象、单个完整围栏和两个相邻对象三种输入。约定只接受一个对象，label 为字符串，count 为非负整数。

## 执行对照

仅在首尾行精确符合约定时剥离波浪线围栏，再对全部剩余文本做严格解析。试着把数字改成字符串。

## 判读结果

示例应保留 A}B 和整数零；相邻对象与字符串数量应拒绝。若只截到第一个右括号，去掉按括号位置切片的代码。

[glm-5.4](../models/glm-5.4.md) · [gpt-5.6-sol](../models/gpt-5.6-sol.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=json-envelope&utm_term=tutorial)
