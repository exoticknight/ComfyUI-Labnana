# Changelog

## 2.0.6 - 2026-12-09

- Added GPT-Image-2.6 and Seedream 5.5 to generation, credit estimation, and
  asynchronous task submission, with per-model size and reference-image limits.
- Verified aspect ratios with the free estimate endpoint, including Seedream
  5.5's `4:5`, `5:4`, and four extreme ratios.
- Excluded development tests from the Comfy Registry installation package.

## 2.0.5 - 2026-10-22

- Added GPT-Image-2.5 Flare and Sunburst with model-aware size, aspect-ratio and
  reference-image validation.
- Added the 4:5 and 5:4 aspect choices needed by GPT-Image-2.5 while preserving
  each model's documented constraints.
- Added an opt-in live smoke test: free estimates by default, with `--generate`
  submitting one 1K image per model.
- Refreshed the English and Chinese model tables and usage notes.

## 2.0.4 - 2026-08-22

- Replaced the low-resolution Registry icon with a crisp 400 px transparent
  project mark combining Labnana's flask with Comfy's node-flow visual language.

## 2.0.3 - 2026-08-22

- Enforced every model's documented aspect-ratio constraints and rejected
  reference-guided 4K requests for `wan2.7-image-pro` before submission.
- Enforced the 20 MB request-body limit across all inline reference images,
  with adaptive JPEG compression and resizing when necessary.
- Protected environment-provided API keys from workflow-controlled custom API
  endpoints; trusted custom endpoints now require
  `LABNANA_ALLOW_CUSTOM_BASE_URL=1`.
- Exposed limited-time credits and free-usage balances on the subscription node.
- Updated the Python baseline to 3.10, refreshed Requests and GitHub Actions,
  added a two-version CI matrix and documented development dependencies.

## 2.0.2 - 2026-08-11

- Added the Labnana logo as the Comfy Registry icon (`assets/icon.png`).

## 2.0.1 - 2026-08-11

- Re-shot the four example-workflow thumbnails to match the 2.0 node layout.
- README install section now points to the Comfy Registry (search "Labnana" in ComfyUI-Manager, or `comfy node registry-install comfyui-labnana`).
- Reworded the package description in usage terms (shown on the registry page).

## 2.0.0 - 2026-08-11

Usage-first repackaging: nodes are now organized around what you want to do, not around API endpoints.

**Breaking changes**

- `Labnana Image Generation` is now the single generation node: it submits an async task, polls and downloads internally (new optional `timeout` input, new outputs `images` / `image_urls` / `task_id`).
- `Labnana Image Generation (Async)` removed — its behavior is what the main node does now. Workflows using it: swap in `Labnana Image Generation`.
- `Labnana Submit Task` / `Get Task` / `List Tasks` moved from the `Labnana/Tasks` category to `Labnana/Advanced`.

**Other**

- Node descriptions rewritten in user terms; the node → endpoint mapping lives in a README appendix.
- README restructured by task (quick start / editing / 4K / cost control / advanced); example workflow `labnana_async_4k` renamed to `labnana_4k`.
- Added a GitHub Action for publishing to the Comfy Registry on `pyproject.toml` changes.

## 1.0.0 - 2026-08-11

Initial release.

- 9 nodes covering the full Labnana OpenAPI surface:
  - Account: `Labnana API Client`, `Labnana Subscription Info`
  - Generate: `Labnana Image Generation` (sync), `Labnana Image Generation (Async)`, `Labnana Estimate Credits`
  - Tasks: `Labnana Submit Task`, `Labnana Get Task`, `Labnana List Tasks`
  - Helpers: `Labnana Load Image From URL`
- Optional `system_prompt` input on all generation nodes (prepended to the prompt; the API has no native system-prompt field).
- Provider auto-derived from model; client-side validation of size/reference-image constraints before spending credits.
- Reference images as inline base64 (auto-downscale/JPEG fallback to fit the 20 MB body limit) and/or `https://`/`gs://` URLs.
- Automatic retry with 20–30 s exponential backoff on rate limiting (code 29998 / HTTP 429).
- API key via node field or `LABNANA_API_KEY` environment variable.
- 4 example workflows with thumbnails in `example_workflows/`, shown in ComfyUI's template browser (text-to-image, image editing, async 4K, account & costs).
