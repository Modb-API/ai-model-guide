[返回模型指南](../README.md)

# DeepSeek ASR 与 TTS：怎样验证数字读音？

合成和转写可以串联做回归，但两个系统可能恰好抵消彼此的错误，需要人工对照。

## 准备样本

准备“订单 007，12 月 3 日下午 2 点，金额 30.05 元”。标明编号逐位读、金额按货币读。

## 执行对照

先人工听合成音，记录读音偏差。再转写合成音和一份人读录音，统一全半角后比对。

## 判读结果

如果两份转写都丢前导零，检查转写与归一化；若仅合成音出错，回听编号位置定位问题。

[deepseek-asr](../models/deepseek-asr.md) · [deepseek-tts](../models/deepseek-tts.md)

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=asr-tts&utm_term=tutorial)
