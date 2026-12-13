# ComfyUI · CGI to Photo

![Four selected steps in the 15-node Qwen edit graph](media/demo.gif)

[Video · 6 seconds](media/demo.mp4) · [Still image](media/cover.png) · [Portfolio](https://github.com/dave-a-ctrl/dave-a-ctrl)

A minimal Qwen Image Edit experiment for testing whether a lighting edit preserves a product's contours. The included panel is a synthetic **input**, so the gap and handle positions are known.

![Test panel with a handle and a vertical seam](reference.png)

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

This reduced graph has been checked offline only. The animation traces selected nodes and shows no generated output. No weights or production presets are distributed. Adapted from my automotive workflow with AI assistance.
