# What only the person can do

Everything here is free. None of it is required to keep planning; it is required to test and use AI
video/image generation on a GPU. Never paste tokens or passwords into the chat or into files in this
repository. Do these in your browser; nothing runs on your PC.

## 1. Hugging Face account + read token (unblocks ZeroGPU Spaces: FLUX schnell, Qwen-Image-Edit, Wan, Hunyuan3D)
1. Create a free account at https://huggingface.co/join and verify the email.
2. https://huggingface.co/settings/tokens → **Create new token** → type **Read** → copy it.
3. Give it to the cloud session the safe way: when a Claude Code session asks for a credential for
   `huggingface.co`, paste it into the secure form (never into chat). Alternatively add it as a network
   secret of the environment in the claude.ai environment settings.
Limits: free accounts get a small daily ZeroGPU allowance (docs in 2026 say about 5 minutes/day; check
the live page https://huggingface.co/docs/hub/spaces-zerogpu). New accounts may need to be 30+ days old
to host their own ZeroGPU Spaces; using public Spaces does not.
Note: the token is injected by the proxy only for the host it is saved for; Spaces also call
`*.hf.space` hosts, so the first test will confirm whether the injection covers the Space calls.

## 2. Kaggle account with GPU (unblocks Wan2GP / Wan 2.2 / LTX on T4x2 or P100, ~30 h/week)
1. Create an account at https://www.kaggle.com and **verify a phone number** (Settings → Phone
   verification); GPU and internet in notebooks require it.
2. New Notebook → File → Import Notebook → upload `studio/cloud/wan2gp_free_gpu.ipynb` from this repo.
3. Right panel: Accelerator **GPU T4 x2**, Internet **On**. Run the cells.
4. Optional, for automation later: Settings → API → **Create New Token** downloads `kaggle.json`.
   Keep it on your PC; do not commit it. A session can receive it through the secure credential form.

## 3. Google Colab (alternative to Kaggle)
1. https://colab.research.google.com → File → Upload notebook → `studio/cloud/wan2gp_free_gpu.ipynb`.
2. Runtime → Change runtime type → **T4 GPU**. Run the cells. Free-tier limits are unpublished and
   vary; sessions end when idle.

## 4. ChatGPT Images (manual only)
There is no free API. If you want a reference image from it, generate it in the ChatGPT app, download it
and put it in `studio/library/references/` or a character's `refs/` folder, noting "made in ChatGPT
(date)" in the sheet. Read the current OpenAI terms for commercial use first.

## 5. Optional free keys
- Pollinations (removes the logo watermark and the 1 image/45 s limit): https://enter.pollinations.ai
- Freesound API (search CC0 sound effects): https://freesound.org/apiv2/apply
Same rule: give keys through the secure credential form, never in files.

## 6. Decisions only you make
- Choose the concept(s) to pilot and approve the creative direction (style, narrator voice).
- Approve each finished cut: `python3 studio/scripts/checkpoint.py approve <slug> --i-am-the-human --note "..."`.
- Create the channel and publish, by hand, when you decide.
