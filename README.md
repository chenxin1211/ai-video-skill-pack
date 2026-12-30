# AI Video Skill Pack · AI 短视频全流程技能包

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Skills](https://img.shields.io/badge/skills-14-blue.svg)
![Tools](https://img.shields.io/badge/tools-11-orange.svg)
![Zero dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)
![Bilingual](https://img.shields.io/badge/docs-中文%20%2F%20English-lightgrey.svg)

**人物每条视频长得不一样、提示词像散文画面乱晃、生成完才发现脸崩整条重做——这个包专治这三件事。** 十四套实战方法打通成一条流水线，配十一个零依赖小工具，装进任意 AI Agent 就能用，不绑定任何模型厂商。

**Same face in every clip, prompts with numbers instead of prose, and glitches caught per segment — not after full generation.** Fourteen field-tested skills joined into one pipeline, plus eleven zero-dependency tools. Works with any AI agent; not tied to any model vendor.

```bash
git clone https://github.com/chenxin1211/ai-video-skill-pack.git
python3 ai-video-skill-pack/tools/prompt_builder.py --example   # 30 秒看它怎么切段出提示词
```

> 技能本体是 Markdown 文件：支持 Skill 的 Agent 直接装，通用聊天 AI 复制粘贴就能用，本地工具生成的提示词可粘到即梦 / 可灵 / Runway / Seedance 等任意视频工具。详见[怎么用](#怎么用--how-to-use)。
>
> The skills are plain Markdown: install them into a skill-capable agent, paste them into any chat AI, or generate prompts locally for Jimeng / Kling / Runway / Seedance. See [How to Use](#怎么用--how-to-use).

**目录 / Contents**：[技能一览](#技能一览--skills) · [工具一览](#工具一览--tools) · [亮点](#亮点--highlights) · [我们新增了什么](#我们新增了什么--whats-new-in-this-integration) · [快速开始](#快速开始--quick-start) · [怎么用](#怎么用--how-to-use) · [示例流程](#示例流程--example-flow) · [来源与致谢](#来源与致谢--credits) · [License](#license)

## 技能一览 / Skills

| 技能 Skill | 一句话卖点 One-liner |
| --- | --- |
| [character-lock](skills/character-lock/SKILL.md) | 六类角色资产锁住同一张脸，转头侧脸不再靠猜 / Six asset types keep the same face across clips |
| [measurable-prompt](skills/measurable-prompt/SKILL.md) | 形容词全换算成坐标/百分比/秒数，提示词可复现 / Every adjective becomes a coordinate, percent, or second |
| [ugc-video](skills/ugc-video/SKILL.md) | 带货口播 7 步，从台词到剪辑不像影楼广告 / Seven steps from script to edit for talking-head ads |
| [acceptance-pipeline](skills/acceptance-pipeline/SKILL.md) | 分段生成+验收门，哪段崩只重做哪段 / Gated segments; redo only the broken one |
| [douyin-ai-commerce](skills/douyin-ai-commerce/SKILL.md) | 选品/钩子/合规/小额测 ROI，带货先算保本线 / Product pick, hook, compliance, break-even ROI gate |
| [animated-short-film](skills/animated-short-film/SKILL.md) | 叙事动画：画幅锁+故事圣经+N+1 关键帧衔接 / Narrative shorts with aspect lock and match-cut keyframes |
| [ugc-realism](skills/ugc-realism/SKILL.md) | 六处不完美治「太完美像广告」/ Six imperfections that kill the ad look |
| [explainer-video](skills/explainer-video/SKILL.md) | 文字数字必须准时走代码渲染，不靠生成猜 / Deterministic code-rendered explainers |
| [seedance-evidence](skills/seedance-evidence/SKILL.md) | 爆款提示词先溯源看复测，热度不算证据 / Trace viral prompts to source before copying |
| [viral-hook-launch](skills/viral-hook-launch/SKILL.md) | 7 秒发布钩子片：logo 锚点+快慢切+落版 / Seven-second launch hook films |
| [talking-head-edit](skills/talking-head-edit/SKILL.md) | 真人口播剪辑：听写定剪点+复听对字 / Edit real talking-head footage by transcript |
| [stickman-video](skills/stickman-video/SKILL.md) | 无脸火柴人双引擎，日更零视频额度路线 / Faceless stickman, model or code engine |
| [digital-human-koubo](skills/digital-human-koubo/SKILL.md) | 数字人口播：定稿图首尾帧同图+7维声音锁+逐字校验 / Digital-human talking head, same-image loop + 7-dim voice lock |
| [video-shotcraft](skills/video-shotcraft/SKILL.md) | 真实 UI 产品宣传片：镜头配方卡+能量曲线+卡点逐帧 QA / Cinematic product promos from real UI, shot recipes + energy curve |

## 工具一览 / Tools

十一个原创工具，纯 Python 标准库、零依赖，退出码可接流水线门禁。Eleven original tools, pure Python stdlib, zero dependencies, exit codes usable as pipeline gates.

| 工具 Tool | 干什么 What it does |
| --- | --- |
| `tools/prompt_builder.py` | 锚点/场景/动作/时长 → 硬参数化提示词+验收清单 |
| `tools/roi_gate.py` | 保本 ROI 门禁 + 口播字速校验 |
| `tools/scene_planner.py` | 动画短片场次/关键帧规划 |
| `tools/realism_linter.py` | 真人感提示词生成前检查 |
| `tools/style_router.py` | 讲解视频风格族路由+五道门 |
| `tools/case_gate.py` | 爆款案例证据评分门 |
| `tools/brand_gate.py` | 发布片品牌单门禁 |
| `tools/gap_lint.py` | 口播听写空档/重录/口气词检查 |
| `tools/engine_router.py` | 火柴人 A 模型 / B 代码引擎路由 |
| `tools/storyboard_lint.py` | 数字人口播分镜逐字/时长校验 |
| `tools/shot_lint.py` | 产品宣传片分镜六项完整性检查 |

## 亮点 / Highlights

- **角色资产库锁脸**：六类视觉资产（三视图 / 七角度转面 / 表情表 / 面部微距 / 比例标注 / 数据表）代替"只喂一张照片"，转头、侧脸不再靠模型猜。
- **提示词硬参数化**：每个形容词换算成坐标、百分比、秒数。换算不出的词，删掉。
- **UGC 真人感 7 步**：台词 → 参考照反推 → 定妆母图 → 分镜 → 首帧 → 生成审片 → 剪辑，带货口播不像影楼广告。
- **验收门流水线**：分段生成、尾帧衔接、抽帧验收，不过门不进下一步，哪段崩只重做哪段。
- **抖音带货测 ROI**（2026-12-24 新增）：选品避雷、三级卖点、前3秒钩子、3图锁外观、合规自检、100–300元小额测的保本 ROI 门禁，附 `tools/roi_gate.py` 计算器（保本 ROI + 口播字速校验）。
- **叙事动画短片**（2026-12-25 新增）：时长→场次换算、画幅锁、故事圣经、N+1 关键帧 match-cut，附 `tools/scene_planner.py` 场次规划器。
- **UGC 真人感**（2026-12-25 新增）：六处不完美规则（不表演/拍摄者犯错/生活痕外观/活背景/房间声/角色表锁身份）+ 十块提示词，治「太完美像广告」；附 `tools/realism_linter.py` 生成前扫美颜词/表演词/缺块。
- **无脸讲解代码视频**（2026-12-26 新增）：文字/数字/图表要准确时不用 AI 生成、改走 Three.js/Canvas 确定性渲染，7 种题材风格族选型（数学/新闻/科学/案件/工程/产品/尺度），附 `tools/style_router.py` 风格路由+五道门禁清单。
- **证据型提示词选型**（2026-12-27 新增）：网上爆款提示词先溯源原帖、看跨模型复测与翻车记录，再套模板只改方括号槽位，热度不算证据；附 `tools/case_gate.py` 案例评分门（出处/模型/复测/坑/槽位五项打分，退出码可接流水线）。
- **7 秒发布钩子片**（2026-12-28 新增）：网站/App/GitHub 项目发布片，品牌单先行、logo 居中锚点、场景先快后慢切、名称落版，附竖屏 9:16 改造与 `tools/brand_gate.py` 品牌门禁（名称/logo/品牌色/截图/版权/闪烁/音频声明，退出码 0/1/2）。
- **真人口播剪辑**（2026-12-29 新增）：听写带时间戳→定剪点→叠化拼剪→复听对字→竖屏排版/双语字幕→配乐让位→自检，附 `tools/gap_lint.py` 查空档/重录/口气词。
- **无脸火柴人视频**（2026-12-29 新增）：先选引擎再开工——A 模型引擎烧视频额度换流畅动作，B 代码引擎分层资产本地渲染零视频额度适合日更；大纲批准+20秒样片两道门，附 `tools/engine_router.py` 按时长/额度/日更路由。
- **数字人口播**（2026-12-30 新增）：一张定稿图+一篇口播稿，首尾帧同图闭环、7 维声音锁定、少段数优先、生成前 7 项硬确认、尾帧收口（嘴闭合/手回位/停顿 0.5s/末帧不闭眼），附 `tools/storyboard_lint.py` 逐字与单段时长校验。
- **真实 UI 产品宣传片**（2026-12-31 新增）：不让模型编界面，真实截图+镜头配方卡（用途/能量/时长/参数/坑）+能量曲线+卡点声音+逐帧 QA，附 `tools/shot_lint.py` 分镜六项检查；方法论源 Vincentwei1021/video-shotcraft（Apache-2.0，约3万星，未复制镜头卡，Remotion 本体许可证另查）。
- **方法论 + 小工具，零依赖**：技能是 Markdown 文件，任何支持 Skill / 系统提示词的 Agent 都能用；附带纯标准库的提示词生成工具，量测只用 ffmpeg/ffprobe。

## 我们新增了什么 / What's New in This Integration

市面上的同类分享大多是单个 skill 各管一段：锁脸的只讲锁脸、写提示词的只讲提示词，中间怎么衔接靠自己摸。这个整合包新增的是把它们打通成一条能直接跑的链路，并补上原分享里没有的工具：

- **十四技能打通一条流水线**：锁脸资产库 → 硬参数化提示词 → UGC 七步 / 真人感检查 / 分段验收 → 抖音带货测 ROI，叙事动画与无脸讲解各有专线，上一环的产出（资产图、锚点、尾帧）直接是下一环的输入，顺序和验收门都写死了，不用自己拼。
- **提示词生成工具 `tools/prompt_builder.py`**（本包原创，纯标准库零依赖）：输入人物锚点、场景、动作、时长，自动输出带坐标/百分比/秒数的结构化提示词——时长自动切 ≤10 秒分段并标注尾帧衔接，景别预设（全身/中景/特写）自动换算面部占比、眼线位置、眨眼间隔；附带逐帧验收清单。支持参数式、交互式和 JSON 输出。
- **中英双语 README + 可直接改的示例**：手势舞、UGC 带货两个完整示例，换题材改锚点就能用。
- **数字人口播线补齐（2026-12-30）**：原十二技能管真人带货/剪辑，缺「定稿图+口播稿→多段数字人口播成片」窄链路。新增 `skills/digital-human-koubo`（首尾帧同图、7 维声音锁、少段数、生成前硬确认、拼音定向修复、接缝核验；方法论源 towardsyoung/muse-digital-human，未复制其脚本/提示词，其根目录无 LICENSE 故只学方法并注明）；原创 `tools/storyboard_lint.py`（纯标准库）：查单段 4–30s 与各段拼接逐字一致，退出码 0/1/2。
- **火柴人线补齐（2026-12-29）**：原十一技能缺无脸动画日更线（讲解线偏图表、叙事线偏故事片）。新增 `skills/stickman-video`（A/B 双引擎选型、两道批准门、人物锚点、商标风格与素材授权警告，方法论源 doorlessai/stickman-video-director MIT 15206星，未复制其脚本/音效库）；原创 `tools/engine_router.py`（纯标准库）：按时长/视频额度/日更/流畅度推荐引擎并输出批准门清单，支持 `--json`。
- **口播剪辑补齐（2026-12-29）**：原十技能管生成，缺真人录完之后的剪辑段。新增 `skills/talking-head-edit`（听写→剪点→叠化→复听对字→排版→混音→自检，方法论源 lishanglong90/koubou-video-edit MIT 235星，未复制其脚本/模型/录音）；原创 `tools/gap_lint.py`（纯标准库）：吃听写分段 JSON 报≥1秒空档、疑似重录、口气词密度，退出码 0/1/2。
- **讲解线补齐（2026-12-26）**：原七技能全是生成式人物/带货/叙事，缺无脸科普与毕设演示这类「文字数字必须准」的确定性代码视频。新增 `skills/explainer-video`（生成 vs 代码渲染判定、风格选型表、关键帧重叠/安全边距门禁，方法论源 doorlessai/explainer-video MIT 6.4k星，未复制其模板代码）；原创 `tools/style_router.py`（纯标准库）：按题材输出风格族、概念节拍数与五道验收门，支持 `--json`。
- **发布片补齐（2026-12-28）**：原九技能管人物/带货/讲解/选型，缺给自己产品做发布宣传片的版式。新增 `skills/viral-hook-launch`（品牌单先行→logo 锚点→快慢切→落版→逐场景联系表验收，方法论源 atharvamhaske/viral-hook-launch MIT 321星，未复制其 Remotion 模板代码）；原创增量：竖屏 9:16 改造规则 + `tools/brand_gate.py`（纯标准库）渲染前查品牌单完整性与版权/闪烁/音频声明。
- **证据门补齐（2026-12-27）**：原八技能管「怎么做」，缺「网上的爆款提示词能不能抄」的判定。新增 `skills/seedance-evidence`（溯源原帖→看复测/翻车→只改槽位→接硬参数与锁脸，方法论源 LearnPrompt/awesome-seedance 2.9k星，代码 MIT/整理 CC BY 4.0，未复制其案例提示词）；原创 `tools/case_gate.py`（纯标准库）：出处30+模型15+复测30+坑15+槽位10 五项评分，≥80 套模板/50–79 小样先测/<50 只当灵感，退出码 0/1/2 可做流水线门禁，支持 `--json`。
- **真人感补齐（2026-12-25）**：原 ugc-video 管口播流程，缺「为什么看着假」的诊断。新增 `skills/ugc-realism`（六规则+十块提示词，与 character-lock 角色表打通）；原创 `tools/realism_linter.py`（纯标准库）：生成前自动扫美颜词、表演词与缺失的真人感模块，`--json` 可接流水线，退出码可做验收门。
- **叙事线补齐（2026-12-25）**：原五技能偏带货/口播，缺讲故事的动画短片。新增 `skills/animated-short-film`（画幅锁、故事圣经、N+1 关键帧衔接），并与 character-lock / measurable-prompt / acceptance-pipeline 打通；原创 `tools/scene_planner.py`（纯标准库）：输入时长/画幅算场次与关键帧数、输出画幅锁提示词与逐阶段验收清单，支持 `--json`。
- **带货闭环补齐（2026-12-24）**：原四技能只管"把片子做出来"，新增 `skills/douyin-ai-commerce` 把选品→对标→锁外观→脚本→出片→测 ROI 串成完整链路，并原创 `tools/roi_gate.py`（纯标准库）：输入售价/净利/投流/成交额算保本 ROI 与放量/关停判定，输入台词/秒数校验 5.5–6.5 字/秒字速。

Most existing shares cover one stage each. This pack's addition is the joined-up pipeline — each stage's output feeds the next — plus an original prompt-builder tool, bilingual docs, and ready-to-adapt examples.

## 快速开始 / Quick Start

1. 把 `skills/` 下十四个 `SKILL.md` 装进你的 Agent（或拼进系统提示词）。
2. 第一次做人物：先跑 `skills/character-lock` 建角色资产库，验收通过再往下。
3. 写提示词时套 `skills/measurable-prompt` 的参数化规则，或直接用工具生成：

```bash
python3 tools/prompt_builder.py --example          # 内置手势舞示例（30秒自动切3段）
python3 tools/prompt_builder.py --interactive      # 交互式一步步填
python3 tools/prompt_builder.py \
  --character "25yo East Asian woman, long straight black hair, mole under left eye" \
  --scene "bright living room" --action "gesture dance" --duration 10
```

4. 带货口播走 `skills/ugc-video` 七步；长片/故事片走 `skills/acceptance-pipeline` 分段验收。
5. 参考 `examples/` 里的示例提示词改成你的题材。

```text
skills/
  character-lock/        # 角色资产库：六类资产锁住同一张脸
  measurable-prompt/     # 提示词硬参数化：坐标/百分比/秒数
  ugc-video/             # 真人感 UGC 带货口播 7 步
  acceptance-pipeline/   # 分段生成 + 验收门流水线
  douyin-ai-commerce/    # 抖音带货：选品/三级卖点/钩子/合规/测ROI
  animated-short-film/   # 叙事动画短片：画幅锁/故事圣经/N+1关键帧
  ugc-realism/           # UGC真人感：六规则+十块提示词
  explainer-video/       # 无脸讲解：代码渲染选型+风格族+门禁
  seedance-evidence/     # 证据型选型：溯源案例+复测+只改槽位
  viral-hook-launch/     # 7秒发布片：品牌单+logo锚点+快慢切+落版
  talking-head-edit/     # 真人口播剪辑：听写/剪点/复听对字/自检
  stickman-video/        # 无脸火柴人：双引擎选型/两道批准门/锚点
  digital-human-koubo/   # 数字人口播：定稿图锚定/7维声音锁/逐字校验
examples/
  gesture-dance.md       # 示例：手势舞人物母版 + 分段提示词
  ugc-product.md         # 示例：UGC 带货口播分镜
tools/
  prompt_builder.py      # 提示词生成工具：锚点/场景/动作/时长 → 硬参数化提示词+验收清单
  roi_gate.py            # 保本ROI门禁 + 口播字速校验（--price 59 --net-profit 20）
  scene_planner.py       # 动画短片场次规划（--duration 60 --aspect 9:16）
  realism_linter.py      # 真人感提示词检查（--prompt "..." / --file / --json）
  style_router.py        # 讲解视频风格路由（--topic math --aspect 9:16 --duration 60）
  case_gate.py           # 爆款案例证据评分门（--source-url/--retests/--pitfalls/--slots）
  brand_gate.py          # 发布片品牌门禁（--name/--logo/--color/--rights-owned）
  gap_lint.py            # 口播听写检查：空档/重录/口气词（segs.json）
  engine_router.py       # 火柴人引擎路由：时长/额度/日更→A模型/B代码
  storyboard_lint.py     # 数字人口播分镜校验：逐字一致/单段4-30s
```

## 怎么用 / How to Use

先说清：**这个包不是一个 AI 模型，也不绑定任何一家**。技能本体是 Markdown 文件（`skills/*/SKILL.md`），本质是写给 AI 的操作规范；`tools/prompt_builder.py` 是本地小工具，只负责生成提示词文本。所以放到哪个 AI 都能用，区别只是"喂"的方式不同。下面三种用法任选一种，也可以混着用。

This pack is **not an AI model and is not tied to any vendor**. The skills are Markdown files — operating rules written for an AI — and `tools/prompt_builder.py` is a local tool that only generates prompt text. It works with any AI; only the way you feed it in differs. Pick one of the three ways below, or mix them.

### 适配表 / Compatibility

| 你用的 AI / Your AI | 用法 / How | 说明 / Notes |
| --- | --- | --- |
| Muse、Cursor、Codex 等支持 Skill / 规则文件的 Agent | 用法一：装进技能目录或项目规则 | 一次装好，之后直接下指令调用 |
| ChatGPT、Claude、Gemini、豆包、Kimi 等通用聊天 AI | 用法二：粘贴 SKILL.md 全文 | 不用装任何东西，复制粘贴就能用 |
| 任意 AI 视频生成工具（即梦、可灵、Runway、Seedance 等） | 用法三：本地工具生成提示词再粘贴 | 工具只出提示词文本，生成环节用你顺手的平台 |

### 前置条件 / Prerequisites

- 用法一：一个支持 Skill 或项目规则文件的 Agent（如 Muse、Cursor、Codex）。
- 用法二：任意能聊天的 AI，零安装；建议用上下文较长的模型，十四个技能全文一次喂完不截断。
- 用法三：本机装有 Python 3（`python3 --version` 能输出版本号即可），工具零第三方依赖。
- 三种用法最后都要接一个 AI 图片/视频生成工具出片；本包负责"怎么指挥"，不负责生成本身。

### 用法一：Muse / Agent 类（装成技能）

把 `skills/` 下需要的技能文件夹复制进你的 Agent 的技能目录（具体路径以各工具文档为准；没有技能目录的，把 `SKILL.md` 内容并入项目规则文件如 `AGENTS.md` / `.muserules` 也一样）：

```bash
git clone https://github.com/chenxin1211/ai-video-skill-pack.git
cp -r ai-video-skill-pack/skills/* <你的Agent技能目录>/
```

装好后直接用自然语言调用，Agent 会按技能规范执行：

```text
用 character-lock 给这个人物建角色资产库：25岁东亚女性，长直黑发，左眼下小痣，
黑方领长袖+高腰牛仔裤。先出正面特写给我验收。
```

```text
按 measurable-prompt 把这句改成硬参数化提示词：「美女在客厅跳手势舞，镜头别晃」
```

### 用法二：通用聊天 AI（复制粘贴，零安装）

1. 打开需要的 `skills/<技能名>/SKILL.md`，全文复制。
2. 粘贴到 ChatGPT / Claude / Gemini / 豆包 / Kimi 的**系统提示词**（有自定义指令/GPTs/智能体设置的地方）；没有系统提示入口的，就作为**第一条消息**发出，并在开头加一句："以下是我给你的操作规范，请严格按它执行，收到回复'已就绪'。"
3. AI 回复就绪后，再发你的具体需求，把人物锚点等信息填进模板。

完整对话示例（以 measurable-prompt 为例）：

```text
你：以下是我的操作规范，请严格按它执行，收到回复"已就绪"。
    <粘贴 skills/measurable-prompt/SKILL.md 全文>

AI：已就绪。

你：按规范帮我写一条视频提示词：
    - 人物锚点：25岁东亚女性，长直黑发，左眼下小痣
    - 服装：黑方领长袖上衣 + 高腰牛仔裤
    - 场景：明亮客厅，沙发和落地灯在背景
    - 动作：手势舞，幅度克制
    - 时长：10秒，竖屏 9:16
    输出提示词正文 + 负面词 + 验收清单。

AI：<按规范输出带坐标/百分比/秒数的提示词>
```

把 AI 输出的提示词复制到你的视频生成工具里生成即可。想换技能就开新对话、粘贴另一份 `SKILL.md`；十四个技能也可以拼在一起一次粘贴，让 AI 按流水线顺序执行。

### 用法三：本地工具生成提示词（不依赖聊天 AI）

`tools/prompt_builder.py` 在本机运行，把锚点信息直接算成硬参数化提示词，生成的文本粘贴到任意 AI 视频生成工具（即梦、可灵、Runway、Seedance 等）使用：

```bash
# 1) 先看内置示例长什么样（30秒自动切3段）
python3 tools/prompt_builder.py --example

# 2) 交互式：一步步问你填锚点/场景/动作/时长
python3 tools/prompt_builder.py --interactive

# 3) 参数式：一次给全（景别 full/medium/closeup 自动换算占比与眼线）
python3 tools/prompt_builder.py \
  --character "25yo East Asian woman, long straight black hair, mole under left eye" \
  --wardrobe "black square-neck top, high-waist jeans" \
  --scene "bright living room" \
  --action "gesture dance, restrained amplitude" \
  --duration 30 --shot full --aspect 9:16 \
  --out prompt.txt
```

输出包含每段的提示词正文、负面词、尾帧衔接标注和逐帧验收清单；加 `--json` 可输出 JSON 方便接自己的脚本。全部参数见 `python3 tools/prompt_builder.py --help`。

### 常见问题 / FAQ

**人物总是漂移、每条视频脸不一样怎么办？**
别只喂一张照片。先按 `skills/character-lock` 建六类资产库（尤其七角度转面和面部微距），生成时把资产图和文字锚点一起给模型；文字与参考图冲突时以参考图为准。验收时抽首/中/尾帧对资产库，漂了只重做那一段，不要整条推倒。

**时长超过 10 秒怎么办？**
不要一条提示词硬拉长。按 `skills/acceptance-pipeline` 切成 ≤10 秒的分段逐段生成，上一段的尾帧作为下一段的首帧参考衔接；`prompt_builder.py` 输入总时长会自动帮你切段并标注衔接点。

**生成的提示词放进视频工具效果不好？**
先查三件事：机位有没有写死（固定机位/焦距）、动作幅度有没有给上限百分比、负面词有没有带上（变形手、多余手指、脸部漂移等）。参数化提示词的价值在可复现，一次只改一个参数对比效果，不要整段重写。

**十四个技能必须全用吗？**
不用。只写提示词就用 measurable-prompt（或本地工具）；只做带货口播用 ugc-video；人物要长期复用才需要 character-lock 建库；长片才需要 acceptance-pipeline 分段验收；抖音带货选品和测 ROI 用 douyin-ai-commerce；讲故事的动画短片用 animated-short-film；视频太完美像广告用 ugc-realism 先扫一遍；科普讲解、毕设演示这类文字数字必须准的，用 explainer-video 走代码渲染；抄网上爆款提示词前先用 seedance-evidence + case_gate.py 过证据门；给自己产品做 7 秒发布片用 viral-hook-launch + brand_gate.py；真人录完剪口播用 talking-head-edit + gap_lint.py；无脸火柴人日更用 stickman-video + engine_router.py 先选引擎；定稿图做数字人口播用 digital-human-koubo + storyboard_lint.py 先校验分镜。

## 示例流程 / Example Flow

一条 30 秒带货口播：

1. **锁脸**：定妆母图 → 六格资产图（正面/45°/侧脸/微笑/专注/全身），识别特征（痣、发型、服装）全程一致。
2. **分镜**：A-roll 人物说话 3 段 × 8 秒，B-roll 产品特写 2 段。
3. **参数化提示词**：机位固定、面部占画面高度 55%、眨眼间隔 3–4 秒、说话时产品静止。
4. **分段生成 + 验收**：每段抽首/中/尾帧对资产库，脸漂移或手变形只重做该段。
5. **剪辑发布**：字幕挂台词，勾选 AI 生成标识，音乐用平台曲库。

## 红线 / Ground Rules

- 学结构做原创，不冒充真人账号、不克隆他人声纹。
- 发布勾选 AI 生成标识；音乐用平台曲库，不用无版权音轨。
- 不承诺收益。方法提高出片率，不保证流量和变现。

## 来源与致谢 / Credits

本包为原创整合重写，方法灵感来自以下公开分享（非商用协议内容仅提炼通用方法，未复制文本）：

- Vincentwei1021/video-shotcraft（Apache-2.0）— 真实 UI 产品宣传片镜头配方/能量曲线/卡点 QA 思路（未复制镜头卡原文，Remotion 本体许可证另查）：https://github.com/Vincentwei1021/video-shotcraft
- towardsyoung/muse-digital-human（根目录无 LICENSE，只提炼通用方法）— 数字人口播首尾帧同图/7维声音锁/逐字校验思路：https://github.com/towardsyoung/muse-digital-human
- doorlessai/stickman-video-director（MIT）— 无脸火柴人双引擎/20风格/样片门思路：https://github.com/doorlessai/stickman-video-director
- lishanglong90/koubou-video-edit（MIT）— 口播剪辑听写/剪点/复听对字/自检思路：https://github.com/lishanglong90/koubou-video-edit
- atharvamhaske/viral-hook-launch（MIT）— 7 秒发布片 logo 锚点/快慢切/品牌单思路：https://github.com/atharvamhaske/viral-hook-launch
- LearnPrompt/awesome-seedance（代码 MIT / 整理 CC BY 4.0）— 溯源案例、跨模型复测与模板槽位的证据型选型思路：https://github.com/LearnPrompt/awesome-seedance
- doorlessai/explainer-video（MIT）— 无脸讲解代码视频的风格选型与门禁思路：https://github.com/doorlessai/explainer-video
- ESRHENG/ai-ugc-realism-skill（MIT）— UGC 真人感六规则/十块提示词思路：https://github.com/ESRHENG/ai-ugc-realism-skill
- Frio99/muse-ugc-skills（MIT）— UGC 七步流程：https://github.com/Frio99/muse-ugc-skills
- X @LiEvancool 的 Muse AI 视频教程系列 — 拆爆款→母版→批量主线
- X @tubufanX、Wake 的公开帖 — 角色资产库与分段验收思路
- sonlovinbot-team/Muse-animated-short-film（MIT）— 动画短片场次/关键帧思路：https://github.com/sonlovinbot-team/Muse-animated-short-film
- X @leaf_sanren 长文 + AllenZhan0707/douyin-ai-ecommerce-skill（MIT）— 抖音带货三级卖点/8套结构/测ROI 方法：https://github.com/AllenZhan0707/douyin-ai-ecommerce-skill

## 反馈 / Feedback

用上了、踩坑了、或有想补的技能，欢迎开 Issue 说清你的 AI 工具和题材；提 PR 前请先看[红线](#红线--ground-rules)。如果这个包帮你少重做了一条视频，点个 ⭐ 让更多做 AI 短视频的人看到它。

Issues welcome — tell us your AI tool and use case. If this pack saved you one re-generation, a ⭐ helps other AI-video creators find it.

## License

MIT
