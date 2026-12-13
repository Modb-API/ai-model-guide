# Preserve an explicit zero when refactoring Python defaults

[All workshops](../README.en.md) · [中文](code-zero.md)

A retry delay of zero can mean run immediately. An innocent truthiness check silently changes the contract.

```text
def delay(opts):
    return opts.get("wait") or 5
```

## Set up

Write four cases: a missing key, None, zero and two. Agree that only missing and None should return five. Run the original function and record the failing input.

## Run the comparison

Assign opts.get("wait") to v and return 5 if v is None else v. Compare this with opts.get("wait", 5) on all four cases.

## Check the result

The corrected sequence is 5, 5, 0, 2. A default supplied to get only handles a missing key. Keep the None case so future refactors cannot silently change that distinction.

[kimi-k2.7-code](../models/kimi-k2.7-code.md) · [claude-sonnet-5](../models/claude-sonnet-5.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-zero&utm_term=tutorial-en)
