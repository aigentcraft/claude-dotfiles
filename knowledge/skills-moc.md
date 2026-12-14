---
title: "Skills Knowledge Graph (MOC)"
description: "Central index mapping all installed Antigravity Skills. AIはスキル使用前に skills-graph/relationships.md も参照すること。"
tags: ["skills", "moc", "system-components"]
relationships:
  related_to: ["[[error-graph/moc.md]]", "[[skills-graph/relationships.md]]"]
---

# Skills Knowledge Graph (MOC)

## AIへの必須手順

1. タスクに合うスキルをこの MOC で特定する
2. **[[skills-graph/relationships.md]] を読んで補完スキルを確認する**
3. 補完スキルを基準に従って読み込む
4. 複数スキルを統合してアウトプットを生成する

> 1スキル発見→即実行は禁止。必ずグラフを確認すること。

> **停止中（2026-10-17〜）**: `skill-pdca-error-graph` と `error-graph/moc.md` は、エラーナレッジノードの停止に合わせて使わない。補完先に出てきても読み込まない（`knowledge/error-graph/PAUSED.md`）。

---

## Core Configuration Skills
- [[../skills/auto-sync-rule/SKILL.md|auto-sync-rule]] : Enforces global synchronization rules.
  - 補完: `skill-pdca-error-graph`
- [[../skills/skill-installer/SKILL.md|skill-installer]] : Auto-searches and installs skills from GitHub.
  - 補完: `auto-sync-rule`（インストール後に同期ルールを即適用）、インストール後は relationships.md を必ず更新

## Knowledge & Debugging
- [[../skills/skill-pdca-error-graph/SKILL.md|skill-pdca-error-graph]] : The self-correction engine powering the error graph.
- [[../skills/skill-project-map/SKILL.md|skill-project-map]] : Maintains PROJECT_MAP.md for AI context awareness at scale.
  - 補完: `skill-pdca-error-graph`

## Development & Operations
- [[../skills/slack-remote-run/SKILL.md|slack-remote-run]] : Remote command execution proxy.
  - 補完: `skill-project-map`, `auto-sync-rule`
- [[../skills/skill-hyperbrowser-reference/SKILL.md|skill-hyperbrowser-reference]] : Reference for scraping and Next.js applications.
  - 補完: `skill-project-map`

## Copywriting & SNS
- [[../skills/copywriting/SKILL.md|copywriting]] : Marketing copy for web pages.
  - 補完: `yomiyasu`（日本語のコピーのとき）
- [[../skills/x-viral-writing/SKILL.md|x-viral-writing]] : X(Twitter) viral posts and threads.
  - 補完: `x-image-prompt`, `copywriting`
- [[../skills/ai-social-media-content/SKILL.md|ai-social-media-content]] : AI-powered content for TikTok, Instagram, YouTube, X.
  - 補完: `x-viral-writing`, `x-image-prompt`

## Image Generation
- [[../skills/nanobanana/SKILL.md|nanobanana]] : Gemini image generation (Nano Banana Pro).
  - 補完: `nano-banana-pro-prompts-recommend-skill`
- [[../skills/gpt-image-1-5/SKILL.md|gpt-image-1-5]] : OpenAI GPT Image 1.5 generation & editing.
  - 補完: `nano-banana-pro-prompts-recommend-skill`
- [[../skills/nano-banana-pro-prompts-recommend-skill/SKILL.md|nano-banana-pro-prompts-recommend-skill]] : Recommends from 6000+ image prompts.
  - 補完: `nanobanana`
- [[../skills/x-image-prompt/SKILL.md|x-image-prompt]] : X post eye-catch image prompt generator.
  - 補完: `nanobanana`, `nano-banana-pro-prompts-recommend-skill`

## 日本語の推敲
- yomiyasu（実体は `~/.agents/skills/yomiyasu/`。`npx skills` で導入したので、このリポジトリには入っていない）: AI が書いた日本語の不自然な比喩・あいまいな主述・不要な装飾を直す（nanaism/yomiyasu）。名前を出して頼んだときに使う
  - 補完元: `copywriting`（日本語のコピーの仕上げ）
- humanizer-jp（実体は `~/.agents/skills/humanizer-jp/`。tqkqt0/humanizer-jp、MIT。`npx skills` で導入）: AI が書いた日本語から、AI らしい型を広く探して直す。直すときに元にない数字や体験を足すことがあるので、`yomiyasu` の前に使う
  - 補完: `yomiyasu`（直したあとの確認）
- natural-japanese（実体は `~/.agents/skills/natural-japanese/`。coji/natural-japanese、MIT。`npx skills` で導入）: 書く前に読む人・目的・一番伝えたいことを決める手順と、文書の種類ごとの手引き。プログラムの検査は `uv` で動かす（Mac には 2026-12-14 に入れた）
- high-quality-slides（実体は `~/.agents/skills/high-quality-slides/`。andyqiu847-ai/high-quality-slides、MIT。`npx skills` で導入）: スライドの骨組みを先に作る手順。既定の字体と色は使わない
- akapen（赤ペン。2026-12-14 までの名前は tsuchiya-pdca。個人用のスキル。2026-12-14 から、実体は Google ドライブの中の、ほかの人と共有していないフォルダにあり、`~/.claude/skills/akapen` はそこへのリンク。中に個人の記録が入るので、このリポジトリには入れない）: 資料・スライド・文書・文案を作る・直すときに最初に使う。上の4つを「書く前に固める → 作る → 確認する → 直しを残す」の順に使う
  - 補完: `natural-japanese`, `high-quality-slides`, `humanizer-jp`, `yomiyasu`

---

**Graph Connections:**
[[skills-graph/relationships.md|Skills Complement Graph（補完関係の詳細）]]
[[error-graph/moc.md|Error PDCA MOC（失敗の知識）]]

## References（基礎知識・参照資料）
- [[references/gsap-animation-gallery.md]] — GSAP アニメーション 100 種の基礎（目的→サンプル key の早見表 + 原文コード）。モーション実装前に必ず参照（error-graph uc R14）
