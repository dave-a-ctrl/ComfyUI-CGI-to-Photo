# ComfyUI · CGI to Photo · WIP

**Work in progress.** I am testing whether a lighting edit can retain automotive details and reach photographic quality. The current results still need visual review. The green check below covers graph connections only.

[![Graph check](https://github.com/dave-a-ctrl/ComfyUI-CGI-to-Photo/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/dave-a-ctrl/ComfyUI-CGI-to-Photo/actions/workflows/checks.yml)

![Four selected steps in the 15-node Qwen edit graph](media/cover.png)

[Portfolio](https://github.com/dave-a-ctrl/dave-a-ctrl)

A minimal Qwen Image Edit experiment for testing whether a lighting edit preserves a product's contours. The included panel is a synthetic **input**, so the gap and handle positions are known.

![Test panel with a handle and a vertical seam](reference.png)

## My contribution

I reduced the edit workflow to one input and a fixed seed so I could inspect changes to the handle, panel gap and paint independently of the rest of the production pipeline.

## Run locally

Use a ComfyUI installation with TextEncodeQwenImageEditPlus and FluxKontextMultiReferenceLatentMethod. Supply compatible weights separately under ComfyUI/models.

| Directory | Expected filename |
|---|---|
| diffusion_models | qwen_image_edit_2511_fp8mixed.safetensors |
| text_encoders | qwen_2.5_vl_7b_fp8_scaled.safetensors |
| vae | qwen_image_vae.safetensors |

1. Copy reference.png into ComfyUI/input. Start ComfyUI locally on port 8188.
2. Run **python queue_workflow.py** to check the graph links offline. This does not verify installed models or node compatibility.
3. Run **python queue_workflow.py --queue** to submit one GPU job. Look for CGI_study in the output directory.

## Experiment

[workflow_api.json](workflow_api.json) is an API prompt graph. Node 101:9 sets the edit instruction. Node 101:14 fixes the seed at 303 and runs 40 Euler steps at CFG 4. Change one variable per run. Compare the handle, seam and paint against the input. The image scaling node can change resolution, so align the outputs before measuring displacement.

The diagram traces selected nodes and shows no generated output. No weights or production presets are distributed. Adapted from my automotive workflow with AI assistance.

## Usage rights

The [MIT license](LICENSE) covers my Python code, tests and original code examples. The ComfyUI graph is an adaptation. Check the original workflow and model terms before redistributing them. Documentation, artwork, images and video are excluded from the code license. All rights reserved where applicable. Third-party components retain their own licenses.
