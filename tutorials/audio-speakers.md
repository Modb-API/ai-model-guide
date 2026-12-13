[返回模型指南](../README.md)

# 双人访谈转写怎样检查说话人归属？

文字正确仍可能把提问写成回答。用自录对话分别检查文本和角色标签。

## 练习材料

```text
主持：哪天交稿？
作者：周五。
主持：我周六审阅。
```

## 准备样本

分别录制三句并标好起止点，拼成一段。保留独立音轨作为依据；没有说话人输出时用人工切段补标签。

## 执行对照

把转写结果按时间对齐，允许把编号 1、2 整体映射为主持、作者。再人为交换最后一句的标签复核。

## 判读结果

换错后只有两句归属正确，但三句文字可全部正确。若只统计文本相似度会漏掉审阅责任人的错误。

[deepseek-asr](../models/deepseek-asr.md) · [kimi-k3](../models/kimi-k3.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=audio-speakers&utm_term=tutorial)
