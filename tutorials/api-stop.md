[返回模型指南](../README.md)

# 输出被截断时怎样保留草稿并恢复列表？

半截列表不能直接入库。用行号和结束状态找到可复用部分，避免重试产生重复条目。

## 练习材料

```text
期望 4 行：编号、颜色。
已收：1 蓝；2 绿；3 …
应用状态：达到输出上限
```

## 准备样本

先解析完整行到临时表，把第 3 行标为不完整。保留原问题和已确认的编号集合，不把残句当成事实。

## 执行对照

要求补写 3、4 两行，用“3 黄；4 紫”模拟返回；再故意让补写带上“2 红”，测试冲突分支。

## 判读结果

正常合并为四行。第二轮编号 2 与原值矛盾时应提示复核，不覆盖绿色；若输出必须整体一致，改为整份重生成。

[claude-haiku-4-5](../models/claude-haiku-4-5.md) · [glm-5.4](../models/glm-5.4.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=api-stop&utm_term=tutorial)
