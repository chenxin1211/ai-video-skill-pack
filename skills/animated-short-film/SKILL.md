---
name: animated-short-film
description: Narrative animated short-film pipeline: duration-to-scene math, aspect-ratio lock, character sheets, story bible, N+1 keyframes for match cuts, per-scene mega prompts, voice-over and gated assembly. Use for story/animation shorts, not talking-head commerce.
---

# Animated Short Film · 叙事动画短片

带货包管卖货，这个技能管讲故事：把一句话创意做成场次衔接的动画短片。
Commerce skills sell; this one tells a story — one idea into a match-cut animated short.

## Stage 0 — Lock three things first / 先锁三件事
1. **Duration 时长**: one generated clip ≈ 10s. Scenes = ceil(duration/10). Confirm the scene count with the user before anything else. 场次 = ceil(时长/10)，先锁定。
2. **Language 语言**: decides voice-over, script and discussion language.
3. **Aspect ratio 画幅 (16:9 or 9:16)**: the aspect lock — every reference (character sheet, set sheet, keyframe, first/last frame) must share the exact ratio; mismatched references must be regenerated or cropped, never mixed. Verify with ffprobe at every stage; a wrong ratio is redone immediately, never passed downstream. 所有参考图同画幅，混画幅必重生/裁切，每阶段 ffprobe 验收。

## Seven stages / 七阶段
1. **Character sheets 角色表** — same-ratio multi-angle + expressions; feed the sheet into every later asset (pairs with `character-lock`).
2. **Story bible 故事圣经 (`STORY.md`)** — logline, verbatim character lock, style lock, continuity rules, per-scene beat / first frame / last frame / dialogue / music.
3. **Keyframes K1..K(N+1) 关键帧** — N scenes need N+1 keyframes; scene i ends on K(i+1), scene i+1 starts from it (match cut).
4. **Per-scene mega prompts 分场提示词** — character lock + aspect lock + camera/motion caps + negative terms (pairs with `measurable-prompt`).
5. **Generate + acceptance gate 分段生成验收** — sample first/middle/last frames against the character sheet; redo only the failed scene (pairs with `acceptance-pipeline`).
6. **Voice-over 配音** — one fixed voice, dialogue speed checked; never clone someone else's voice.
7. **Assembly 组装** — ffmpeg concat, subtitles, licensed music; label AI-generated content when publishing.

## Tool / 工具
`tools/scene_planner.py` (original to this pack, stdlib only): duration + aspect → scene/keyframe counts, aspect-lock prompt line, and a per-stage checklist. `--json` for scripting.
