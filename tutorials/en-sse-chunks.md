# Decode a streamed reply across arbitrary byte boundaries

[All workshops](../README.en.md) · [中文](sse-chunks.md)

Test a streaming client without a live endpoint. Split one multibyte character across reads and deliver the remaining two events in one chunk.

```text
data: {"text":"山"}

data: {"text":"海"}


```

## Set up

Encode the fixture as UTF-8 with a blank line after each event. Use a single read as the reference. For the second run, cut immediately after the first byte of 山.

## Run the comparison

Keep one incremental UTF-8 decoder for the entire response. Buffer incomplete lines, dispatch on blank lines, then parse each data payload and append its text field.

## Check the result

Both runs produce two callbacks and the string 山海. A replacement character points to a decoder reset. A JSON parsing error at a chunk boundary suggests an event was dispatched too early.

[gpt-6.2-sol](../models/gpt-6.2-sol.md) · [deepseek-v4-pro](../models/deepseek-v4-pro.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=sse-chunks&utm_term=tutorial-en)
