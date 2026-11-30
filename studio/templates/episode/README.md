# Episode folder

Created by `python3 studio/scripts/checkpoint.py new <slug> --concept <id> --format <fmt>`.
`state.json` is the checkpoint. Each numbered file is one stage's deliverable; fill it, then run
`checkpoint.py done <slug> <stage>`. Media goes under `assets/` (renders are not committed when large:
see studio/docs/RECOVERY.md). `.hyperframes/credit-limit.json` is set to 0 so HyperFrames can never
spend HeyGen credits from this folder.
