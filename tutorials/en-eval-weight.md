# Compare models when task sizes are uneven

[All workshops](../README.en.md) · [中文](eval-weight.md)

Changing a weighting rule can reverse a model ranking. Decide what a score represents before using it for a release decision.

```text
90 summaries and 10 extraction tasks.
A passes 81 and 4. B passes 72 and 9.
```

## Set up

Keep counts alongside percentages. A scores 90% and 40% on the two tasks. B scores 80% and 90%.

## Run the comparison

For equal weight per example, divide total passes by 100. For equal weight per task, average the two percentages for each model. Display both columns together.

## Check the result

Per example A wins 85% to 81%. Per task B wins 85% to 65%. Choose weights from expected traffic or business impact before viewing results and retain both task scores.

[grok-4.7](../models/grok-4.7.md) · [gemini-4-hydrogen-medium](../models/gemini-4-hydrogen-medium.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=eval-weight&utm_term=tutorial-en)
