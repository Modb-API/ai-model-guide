# Keep exceptions attached to the rule in a RAG pipeline

[All workshops](../README.en.md) · [中文](rag-boundary.md)

When a retrieval system answers confidently from half a rule, isolate retrieval before changing the prompt.

```text
P1: Photography is allowed for most exhibits.
P2: Works with a red dot are excluded.
Question: Can I photograph a red-dot exhibit?
```

## Set up

Index each paragraph separately. Run the question with only P1 in context. Ask for an answer, the exact supporting sentence and any missing condition.

## Run the comparison

Repeat with P1 and its next paragraph. Keep the question and decoding settings fixed. Log the retrieved IDs separately from the IDs cited by the answer.

## Check the result

The first answer should defer. The second should say no and cite the exception. If P2 was retrieved but ignored, extract exceptions before applying the general rule. If P2 never arrived, increase the retrieval window.

[deepseek-v4-pro](../models/deepseek-v4-pro.md) · [kimi-k3](../models/kimi-k3.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=rag-boundary&utm_term=tutorial-en)
