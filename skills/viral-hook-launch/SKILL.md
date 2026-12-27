---
name: viral-hook-launch-lite
description: 7秒产品发布钩子片方法论。Use when making a short launch/promo clip for a website, app, GitHub project or Taobao listing: brand assets first, logo anchored center, fast-to-slow scene cuts, editable brand sheet before render, rights/flashing checks. Methodology only, synthesized 2026-12-28 from atharvamhaske/viral-hook-launch (MIT); no third-party code cloned or run.
---

# Viral Hook Launch Lite（7 秒发布钩子片）

来源：atharvamhaske/viral-hook-launch（MIT，321 星 GitHub API 实查 2026-12-27 晚，12-23 建仓、12-27 仍在推）https://github.com/atharvamhaske/viral-hook-launch
原项目：给一个网站链接，读名称/logo/品牌色/字体/标题/截图，用 Remotion 渲染 1920×1080、60fps、约 7 秒发布片（logo 居中、约 30 个场景先快后慢切、最后名称落版），无声。本技能只取方法，不克隆整仓、不跑其安装/渲染脚本；要真渲染时再单独审依赖（Remotion 个人/小公司免费、大公司需商用许可，以其官网为准）。

## 核心流程
1. 先出品牌单、再渲染：名称、logo、主色（只用品牌色+黑白）、字体、标题文案、截图清单先落成一份可编辑的 brand.json/表格，人工核对后再出片。自动抓取会抓错（名称变域名、标题抓到首屏最大字），抓取结果永远是草稿不是事实。
2. Logo 锚点不动、场景围着它切：logo 固定居中，界面/设备/卡片墙等场景在周围快速切换，节奏先快后慢，最后一拍名称落版——观众记住的是品牌，不是某个界面。
3. 文案只用自己的：标题与卖点从产品自身文案改写，不编造功能与数字；一屏一个词组，7 秒只讲一个钩子。
4. 逐场景验收：渲染后抽联系表（每场景一帧）逐张看 logo 是否居中、文字是否溢出、截图是否真实；自动抓错的品牌项改 brand 单重渲染，不在成片上打补丁。
5. 竖屏改造（本包新增）：发抖音/小红书时改 9:16，logo 锚点上移至画面上三分之一、场景卡片改纵向堆叠、安全边距避开平台 UI；横屏原版适合 X/GitHub/README。

## 红线
- 只给自己拥有或受雇的产品做片；logo、字体、截图归权利人，示例素材不随代码许可。
- 无声是默认：加音乐必须用有版权的音轨或平台曲库。
- 首秒明暗快切可能影响光敏人群，发布时标注闪烁提示；能降频就降频。
- 不承诺「viral」：这是发布片版式方法，不保证播放量。
