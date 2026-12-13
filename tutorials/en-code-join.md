# Stop double counting orders after a one-to-many join

[All workshops](../README.en.md) · [中文](code-join.md)

Check the grain of a report with two orders of equal value. This catches an incorrect fix based on distinct amounts.

```text
Orders: O1=30, O2=30.
Lines: O1 tea, O1 cup, O2 plate.
```

## Set up

Expand the joined rows by hand. Summing the order amount gives 30 + 30 + 30, even though the original table has only two orders.

## Run the comparison

Group lines by order ID first, then left join those counts back to orders. Add a third order worth 10 with no lines to check whether the join drops it.

## Check the result

The original total is 60 and the extended total is 70. Summing distinct amounts gives 30 in the first run. Use the order ID to identify a purchase and keep the amount as a measure.

[claude-opus-5-5](../models/claude-opus-5-5.md) · [kimi-k2.7-code](../models/kimi-k2.7-code.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-join&utm_term=tutorial-en)
