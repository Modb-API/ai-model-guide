# Measure cost per accepted output, including retries

[All workshops](../README.en.md) · [中文](cost-success.md)

Low request prices can hide expensive rework. Use a fixed acceptance rule and a consistent unit of delivery.

```text
Illustrative batch A: 100 calls, $12, 60 accepted.
Batch B: 100 calls, $15, 90 accepted.
```

## Set up

Count each accepted job once. Include failed attempts and retries in the numerator. Record the same acceptance criteria for both batches.

## Run the comparison

Compare cost per call first. Then divide spend by accepted jobs. Add $3 in retries to A and assume those retries recover 15 additional jobs.

## Check the result

A costs $0.20 per accepted job and B about $0.167. After retries A still costs $15 / 75 = $0.20. Report a batch with no accepted output as undefined, never as free.

[minimax-m3](../models/minimax-m3.md) · [minimax-m4](../models/minimax-m4.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=cost-success&utm_term=tutorial-en)
