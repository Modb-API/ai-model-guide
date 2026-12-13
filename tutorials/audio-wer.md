[返回模型指南](../README.md)

# 语音转写怎样手算词错误率？

先约定切词和标点规则，再算替换、删除与插入。用一个能手工对齐的例子核对统计脚本。

## 练习材料

```text
参考：今天 下午 三点 开会
转写：今天 下午 四点 准时 开会
```

## 准备样本

把空格当作切词边界，参考文本共有四个词。先对齐不变的开头与结尾，再比较中间部分。

## 执行对照

把“三点”对“四点”记一次替换，“准时”记一次插入。再去掉插入词重算，保持分母不变。

## 判读结果

首轮为 2÷4＝50%，次轮为 1÷4＝25%。如果算成 40%，检查是否错把转写词数当作参考词数。

[deepseek-asr](../models/deepseek-asr.md)

## 配套工具

- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=audio-wer&utm_term=tutorial)
