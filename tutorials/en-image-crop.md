# Design a wide product image that survives a square crop

[All workshops](../README.en.md) · [中文](image-crop.md)

Measure the usable central region before generating a banner. A handle or a shadow can be lost even if the product body is centered.

```text
1600 by 900 banner. Blue kettle on white, handle on the right. Keep its silhouette inside the central 800 pixels.
```

## Set up

Draw a 900-pixel square centered on the banner. Its horizontal limits are 350 and 1250. Include the handle, spout and shadow in the bounding box.

## Run the comparison

Normalize candidates to the target canvas and apply the same center crop without repositioning. Compare the smallest visible margin on each side at thumbnail size.

## Check the result

A silhouette from x=400 to x=1200 leaves 50 pixels on either side. If the handle crosses the boundary, reduce the subject scale before requesting a separate square composition.

[nano-banana-2.1](../models/nano-banana-2.1.md) · [gpt-image-2.6](../models/gpt-image-2.6.md)

[Check availability and pricing](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-crop&utm_term=tutorial-en)
