# Capture usage after the last visible token

[All workshops](../README.en.md) · [中文](usage-tail.md)

A stop signal can finish the animation before accounting data arrives. Replay three normalized client events to test this edge case.

```text
{"delta":"OK"}
{"finish":"stop"}
{"usage":{"in":12,"out":3}}
```

## Set up

Use separate fields for visible text, generation status and usage. Treat this as a local fixture, not a provider-specific wire format.

## Run the comparison

Process each line in order. Stop the animation on finish and keep handling the remaining events. Run the same fixture again without the third line.

## Check the result

The UI should contain one message reading OK. The full trace has 15 units of usage. A missing final event means unknown usage, so do not initialize it to zero or insert an empty message.

[gpt-6.1-sol](../models/gpt-6.1-sol.md) · [grok-4.7](../models/grok-4.7.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=usage-tail&utm_term=tutorial-en)
