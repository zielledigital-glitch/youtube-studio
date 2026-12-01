# Four production pipelines compared

Same test brief for all: one adult character (the "test walker"), the night alley, walk → stop → look
around → notice a light → small reaction, 4 shots (wide, medium tracking, close-up, over-the-shoulder
reverse). Neutral content. Results are only claimed where a test ran.

| | A: 3D traditional automated | B: generative video | C: hybrid 3D + generative | D: 2.5D / stylised cinematic |
|---|---|---|---|---|
| How | MPFB human (CC0) + CMU mocap retarget + Poly Haven set + Blender cameras/lights, Cycles | reference images (Qwen-Image / FLUX schnell) → Wan 2.2 I2V / Animate or LTX on a free GPU | Blender blocking renders (pose, depth, layout) as conditioning → Wan 2.2 (VACE / Animate / I2V) restyles and adds organic motion | same 3D scene rendered with toon shading + ink lines (graphic-novel) or layered cards; cheaper renders |
| Tested here | **yes** (stills + 160-frame 1080p sequence) | **no** - blocked: ZeroGPU anonymous refused (2026-11-30), no Kaggle/Colab account | **no** - needs B's GPU | **partly** - one still in graphic-novel shading |
| Character consistency | perfect by construction (same model/rig) | depends on reference conditioning; drift risk per clip (UNTESTED) | high: identity from 3D, look from model (UNTESTED) | perfect by construction |
| Motion quality | real mocap body motion; hands/face weak; required two fixes (rest-pose alignment, ground lock) | can be very organic (cloth, hair, water); physics errors common in open models (SECONDARY) | 3D motion + generative finish (UNTESTED) | stepped/posed by design |
| Camera control | exact | prompt-level, weak | exact (from 3D) | exact |
| Faces / expression | generic MPFB faces; expressions not animated yet | potentially richer (UNTESTED) | potentially richer (UNTESTED) | stylisation hides limits |
| Cost per 1080p second | ~30 s CPU per frame → ~15 min CPU per second of video here; GPU notebook expected much faster (UNMEASURED) | GPU minutes per 5 s clip (UNMEASURED) | A + B | lower than A (fewer samples needed) |
| Licences | CC0 assets, CMU terms, GPL tools (outputs ours) | Apache-2.0 models (Wan 2.2, Qwen-Image, FLUX schnell) | same | same as A |
| Automation | full (scripts in `studio/scripts/blender/`) | notebook + Wan2GP headless queue / MCP | notebook | full |
| Main risk | uncanny/generic humans; render time | inconsistency, artefacts, quotas | complexity; GPU time | can look cheap if done poorly |

## Recommendation (judgment, to be confirmed by the person)
1. **A is the backbone**: it is the only pipeline proven here, it gives perfect continuity and full
   camera control, and its weaknesses are known and fixable (faces, hands, hair, render time).
2. **C is the most promising upgrade** once a GPU notebook works: keep A's control and continuity, use
   Wan 2.2 to raise surface realism and secondary motion. Test it first when the person enables Kaggle.
3. **B alone** for organic inserts (water, fire, crowds in the distance), not for recurring characters.
4. **D** as a deliberate style choice for some concepts (OS-2, NS-3, RP-3, TW-3), not as a fallback.
Scores for A and D: see `09_ART_QA.md`.
