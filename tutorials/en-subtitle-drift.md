# Fix progressive subtitle drift with two anchors

[All workshops](../README.en.md) · [中文](subtitle-drift.md)

A constant offset cannot correct a subtitle track that falls further behind toward the end. Fit a linear correction and reserve one line for validation.

```text
Audio anchors: 10 s and 110 s.
Subtitle anchors: 11 s and 113 s.
Holdout subtitle: 62 s.
```

## Set up

Measure the two errors independently: one second at the first anchor and three seconds at the second. Save a copy of the untouched subtitle file.

## Run the comparison

Apply new = 10 + (old - 11) * 100 / 102 to both start and end times. Round only at export, then check for overlap and listen to the middle line.

## Check the result

The holdout maps to 60 seconds. If both ends align but the middle jumps after a cut, split the timeline at that edit and fit each continuous section separately.

[deepseek-asr](../models/deepseek-asr.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=subtitle-drift&utm_term=tutorial-en)
