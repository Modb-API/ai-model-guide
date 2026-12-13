# Check a bar chart with a truncated axis

[All workshops](../README.en.md) · [中文](vision-axis.md)

A bar that looks three times taller may represent a small change in value. Separate measurements on the screen from the quantities on the axis.

```text
Axis starts at 90, ticks every 5. A = 95, B = 105.
```

## Set up

Draw the chart in a spreadsheet and turn off the data labels. Ask the vision model to read the baseline and both endpoints before computing any percentage.

## Run the comparison

Ask for the ratio of visible heights and the relative increase from A to B. Redraw with a zero baseline and repeat using the same prompt.

## Check the result

The cropped heights are 5 and 15. The increase is 10 divided by 95, about 10.53%, on both charts. If the estimate changes, request the original denominator explicitly.

[kimi-k3.1-pro](../models/kimi-k3.1-pro.md) · [gemini-3-pro-preview](../models/gemini-3-pro-preview.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=vision-axis&utm_term=tutorial-en)
