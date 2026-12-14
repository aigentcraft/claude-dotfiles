# GRAPH_RAG.md - claude-dotfiles

AIへの指示: 新しいセッション開始時・ファイル追加・構造変更時にこのファイルを読み、プロジェクト構造を即座に把握すること。

---

## ノード一覧

| ID | 種別 | パス | 説明 |
|---|---|---|---|
| N1 | dir | `/` | リポジトリルート |
| N2 | file | `CLAUDE.md` | グローバル設定・作業状態・ルール |
| N3 | file | `GRAPH_RAG.md` | このファイル。プロジェクト構造グラフ |
| N4 | file | `README.md` | 公開向けドキュメント |
| N5 | file | `settings.json` | Claude Code のフック設定 |
| N6 | dir | `scripts/` | 同期・セットアップスクリプト群 |
| N7 | file | `scripts/sync.sh` | antigravity-dotfiles との知識同期 |
| N8 | file | `scripts/bootstrap.sh` | 新マシン初回セットアップ |
| N9 | dir | `skills/` | インストール済みスキル群 |
| N10 | dir | `knowledge/` | 知識ベース（error-graph + skills-graph） |
| N11 | file | `knowledge/skills-moc.md` | スキル MOC（スキル一覧・手順・グラフへのリンク） |
| N12 | dir | `knowledge/skills-graph/` | スキル補完グラフ |
| N13 | file | `knowledge/skills-graph/relationships.md` | スキル間補完エッジの定義（中央グラフ） |
| N14 | dir | `knowledge/error-graph/` | PDCA エラー知識グラフ（2026-10-17〜 停止中・既存ノードは保存） |
| N15 | file | `knowledge/error-graph/moc.md` | エラー MOC（Quick Rules + クラスター一覧） |
| N16 | dir | `knowledge/error-graph/clusters/` | トピック別クラスターサマリー |
| N17 | dir | `knowledge/error-graph/nodes/` | 個別エラーノード |
| N18 | file | `knowledge/me.md` | ユーザー個人コンテキスト（Profile・Goals・会話ログ・成長軌跡） |
| N19 | file | `knowledge/error-graph/PAUSED.md` | エラーナレッジノードの停止スイッチ兼再開手順（あればノード用スクリプトは即終了） |
| N20 | file | `DEV_LOG.md` | 開発履歴（追記専用） |
| N21 | file | `scripts/{validate-nodes,extract-pdca,generate-moc}.{sh,ps1}` | エラーノード用スクリプト（検証・コミットからの抽出・MOC 生成） |
| N22 | skill（リポジトリ外） | `~/.agents/skills/yomiyasu/` | AI が書いた日本語の推敲スキル（nanaism/yomiyasu v2.1.3）。`npx skills add --global` で導入し、`~/.claude/skills/yomiyasu` からジャンクションでつなぐ。このリポジトリでは同期しない |
| N23 | skill（リポジトリ外） | `~/.agents/skills/humanizer-jp/` | AI らしい型を広く探して直すスキル（tqkqt0/humanizer-jp）。2026-12-13 に Mac に導入。`yomiyasu` の前に使う |
| N24 | skill（リポジトリ外） | `~/.agents/skills/natural-japanese/` | 書く前に読む人・目的・一番伝えたいことを決めるスキル（coji/natural-japanese）。2026-12-13 に Mac に導入 |
| N25 | skill（リポジトリ外） | `~/.agents/skills/high-quality-slides/` | スライドの骨組みを先に作るスキル（andyqiu847-ai/high-quality-slides）。2026-12-13 に Mac に導入 |
| N26 | skill（リポジトリ外・個人用） | `~/.claude/skills/akapen/`（2026-12-14 までの名前は tsuchiya-pdca） | N22〜N25 を「書く前に固める → 作る → 確認する → 直しを残す」の順に使うスキル。個人の記録が入るので、このリポジトリでは同期しない（2026-12-14 から、実体は Google ドライブの中の、ほかの人と共有していないフォルダ。`~/.claude/skills/tsuchiya-pdca` はそこへのリンク） |

---

## エッジ（関係性）

| From | To | 関係 | 説明 |
|---|---|---|---|
| N2 | N5 | 参照 | CLAUDE.md がフックのルールを定義 |
| N5 | N6 | 実行 | settings.json が scripts/ のフックを登録 |
| N7 | N10 | 同期 | sync.sh が knowledge/ を antigravity-dotfiles と同期 |
| N8 | N2 | 適用 | bootstrap.sh が CLAUDE.md を ~/.claude/ に配置 |
| N9 | N11 | 索引 | skills-moc.md が skills/ 全体を索引化 |
| N11 | N13 | 参照 | スキル使用時に補完グラフへ誘導 |
| N13 | N9 | 制御 | relationships.md がどのスキルを組み合わせるか定義 |
| N15 | N16 | 集約 | MOC がクラスターを集約・索引化 |
| N16 | N17 | 集約 | クラスターがノードを集約・要約 |
| N11 | N15 | 相互参照 | skills-moc ↔ error-moc で知識体系を横断 |
| N18 | N2 | 強化 | me.md が CLAUDE.md のルール適用を個人化・文脈化 |
| N10 | N18 | 包含 | knowledge/ が me.md を含む（セッション開始時一括適用） |
| N19 | N21 | 停止 | PAUSED.md があるとノード用スクリプトは何もせず終了 |
| N2 | N19 | 参照 | CLAUDE.md の「停止中」節が停止範囲・再開手順として参照 |
| N7 | N21 | 実行 | sync.sh / sync.ps1 と push 前フックがノード用スクリプトを呼ぶ |
| N13 | N22 | 制御 | relationships.md の「日本語推敲クラスター」が copywriting → yomiyasu を定義 |
| N11 | N22 | 索引 | skills-moc.md の「日本語の推敲」節が yomiyasu を索引化 |
| N2 | N22 | 参照 | CLAUDE.md の「日本語の文章の推敲ルール」が、日本語の文章を書くときに yomiyasu を使わせる |
| N26 | N22〜N25 | 制御 | akapen が、4つのスキルを使う順番と、食い違う所の扱いを持つ |
| N13 | N23〜N26 | 制御 | relationships.md の「日本語推敲クラスター」が、akapen → 4つのスキル、humanizer-jp → yomiyasu を定義 |
| N11 | N23〜N26 | 索引 | skills-moc.md の「日本語の推敲」節が索引化 |

---

## クラスター（機能グループ）

```
[知識体系]
  knowledge/
    ├── me.md                 ← ユーザー個人コンテキスト（最優先で読む）
    ├── skills-moc.md         ← スキルの地図
    ├── skills-graph/         ← スキル間関係（補完グラフ）
    └── error-graph/          ← 失敗知識（PDCA・2026-10-17〜 停止中）
          ├── PAUSED.md       ← 停止スイッチ兼再開手順
          ├── moc.md
          ├── clusters/
          └── nodes/

[設定・同期]
  CLAUDE.md + settings.json + scripts/
    → Claude Code の動作ルールと環境同期を担う

[スキル実行層]
  skills/
    → 実際の機能を提供するスキルファイル群
    → skills-moc.md と relationships.md に索引・関係が記録される
```

---

## 現在の開発フォーカス

- **エラーナレッジノードの停止**（2026-10-17）
  - ユーザー判断で、エラーノード・UC ノードの作成・更新・参照を止めた（既存ノードは保存）
  - 停止スイッチ兼再開手順: `knowledge/error-graph/PAUSED.md`（N19）
  - 知識読み込み順序: me.md → skills-moc（error-graph は読まない）
- **動画・モーションリールの制作ルール**（2026-10-18）
  - CLAUDE.md に「HyperFrames の書式で作る・章ごとのサブコンポジション・見せるときは Studio も開く」の節を追加（ファイル構成の変更はなし）
- **yomiyasu スキルの導入**（2026-10-23）
  - `nanaism/yomiyasu` v2.1.3 を `npx skills` で導入（N22）。補完グラフに「日本語推敲クラスター」を追加
  - スキル本体はリポジトリ外（`~/.agents/skills/`）なので、Mac では同じコマンドで別に入れる
  - CLAUDE.md に「日本語の文章の推敲ルール」を追加（README の 1 行。リポジトリ版と `~/.claude/CLAUDE.md` の両方）
- **日本語のスキル3つの導入と、個人用のスキル tsuchiya-pdca**（2026-12-13）
  - Mac に humanizer-jp・natural-japanese・high-quality-slides を `npx skills` で導入（N23〜N25）。Mac の yomiyasu は 3.5.1
  - 4つのスキルを順番に使う個人用のスキル tsuchiya-pdca を作った（N26。リポジトリ外）。補完グラフと索引に追記
- **tsuchiya-pdca を最初に使う決まりと、置き場の変更**（2026-12-14）
  - CLAUDE.md に「資料・文書・文案を作るときのスキル」の節を追加した
  - N26 の実体を Google ドライブに移した（Mac ではリンク）。Mac に `uv` を入れ、N24 のプログラムの検査を動かせるようにした
- **tsuchiya-pdca の名前を akapen（赤ペン）に変更**（2026-12-14）
  - N26 の置き場とリンクの名前を変えた。中身は変えていない

---

## メンテナンスルール

| 条件 | アクション |
|---|---|
| 新しいファイル/ディレクトリを作成した | ノード一覧に追記し、関連エッジを追加 |
| スキルを追加した | N9 配下にノード追加・relationships.md に補完エッジ検討 |
| commit & push 時 | CLAUDE.md の作業状態と同時に更新 |
