# AI Video Skill Pack · AI 短视频全流程技能包

> 一套给 AI Agent 用的短视频生产技能：**锁脸人物一致性 + 提示词硬参数化 + UGC 带货口播 + 分段验收流水线**。
> A skill pack for AI agents that produce short videos: character consistency, measurable prompts, UGC talking-head ads, and a gated acceptance pipeline.

做 AI 短视频最常见的三个崩法：人物每条视频长得不一样、提示词写得像散文导致画面乱晃、生成完才发现脸崩了整条重做。这个技能包把四套实战方法整合一条流水线，专治这三件事。

The three ways AI short videos usually fail: the character looks different in every clip, prose-like prompts make the camera drift, and face glitches are only caught after full generation. This pack merges four field-tested methods into one pipeline that fixes all three.

## 亮点 / Highlights

- **角色资产库锁脸**：六类视觉资产（三视图 / 七角度转面 / 表情表 / 面部微距 / 比例标注 / 数据表）代替"只喂一张照片"，转头、侧脸不再靠模型猜。
- **提示词硬参数化**：每个形容词换算成坐标、百分比、秒数。换算不出的词，删掉。
- **UGC 真人感 7 步**：台词 → 参考照反推 → 定妆母图 → 分镜 → 首帧 → 生成审片 → 剪辑，带货口播不像影楼广告。
- **验收门流水线**：分段生成、尾帧衔接、抽帧验收，不过门不进下一步，哪段崩只重做哪段。
- **纯方法论，零依赖**：全部是 Markdown 技能文件，任何支持 Skill / 系统提示词的 Agent 都能用；量测只用 ffmpeg/ffprobe。

## 快速开始 / Quick Start

1. 把 `skills/` 下四个 `SKILL.md` 装进你的 Agent（或拼进系统提示词）。
2. 第一次做人物：先跑 `skills/character-lock` 建角色资产库，验收通过再往下。
3. 写提示词时套 `skills/measurable-prompt` 的参数化规则。
4. 带货口播走 `skills/ugc-video` 七步；长片/故事片走 `skills/acceptance-pipeline` 分段验收。
5. 参考 `examples/` 里的示例提示词改成你的题材。

```text
skills/
  character-lock/        # 角色资产库：六类资产锁住同一张脸
  measurable-prompt/     # 提示词硬参数化：坐标/百分比/秒数
  ugc-video/             # 真人感 UGC 带货口播 7 步
  acceptance-pipeline/   # 分段生成 + 验收门流水线
examples/
  gesture-dance.md       # 示例：手势舞人物母版 + 分段提示词
  ugc-product.md         # 示例：UGC 带货口播分镜
```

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

- Frio99/muse-ugc-skills（MIT）— UGC 七步流程：https://github.com/Frio99/muse-ugc-skills
- X @LiEvancool 的 Muse AI 视频教程系列 — 拆爆款→母版→批量主线
- X @tubufanX、Wake 的公开帖 — 角色资产库与分段验收思路

## License

MIT
