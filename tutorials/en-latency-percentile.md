# Reproduce p50 and p95 latency from ten observations

[All workshops](../README.en.md) · [中文](latency-percentile.md)

Small datasets make it easy to see how percentile conventions affect a report. Use nearest rank throughout this exercise.

```text
Milliseconds: 90, 120, 100, 110, 150, 140, 160, 130, 170, 900.
```

## Set up

Sort the observations in ascending order. Number them from one and define rank as the ceiling of the sample count times the percentile fraction.

## Run the comparison

Read the fifth and tenth observations. Replace the 900 ms outlier with 180 ms, sort again, and calculate both percentiles under the same rule.

## Check the result

The median by nearest rank stays at 130 ms while p95 drops from 900 to 180 ms. Here p95 equals the maximum. Collect more observations before treating it as a stable tail estimate.

[gemini-4-neon-low](../models/gemini-4-neon-low.md) · [kimi-k3.1-pro-highspeed](../models/kimi-k3.1-pro-highspeed.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=latency-percentile&utm_term=tutorial-en)
