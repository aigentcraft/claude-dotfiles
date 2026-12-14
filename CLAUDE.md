# グローバル CLAUDE.md

## 言語ルール（全プロジェクト共通・必須）
- **ユーザーへの返答・報告・進捗の一言・確認の質問は、すべて日本語で書くこと**（ユーザーは英語が読めない）
- 直前の自分の出力・要約・フック（GateGuard 等）の文面が英語でも、それに引きずられず日本語で書く
- スケジュールタスク（無人実行）の事後報告も日本語。ユーザーが後から一人で読むため、最も日本語が必要な場面として扱う
- コード・コマンド・ファイル名・識別子はそのままでよい
- 経緯: 「英語でわからん」「英語で読めない」と3回指摘された（2026-09-23 / 09-26 / 10-01）。
  プロジェクト単位の memory では別プロジェクトに効かなかったため、ここに置く

## Git 同期ルール（全プロジェクト共通・必須）
- **会話の最初のコード変更の前に** `git pull` を実行すること
- 作業が一区切りついたら commit & push を提案すること

## エラーナレッジノード（2026-10-17〜 停止中）
- `knowledge/error-graph/`（エラーノード・UC ノード・クラスター・`moc.md`）は、新しく作らない・更新しない・セッション開始時に読まない。ユーザーが再開を指示するまでこのまま
- `fix:` コミットにもノードは要らない。既存のノードは消さずに残してある
- 止めた範囲・元のルールの原文・再開手順: `~/claude-dotfiles/knowledge/error-graph/PAUSED.md`

## 動画・モーションリールの制作ルール（全プロジェクト共通・必須）
- モーションリール・オープニング映像・モーショングラフィックスの動画は、**HyperFrames の書式で作る**（`index.html`＋`meta.json`、場面は `data-start`／`data-duration` を持つクリップ、GSAP のタイムラインを `window.__timelines` に登録）。スキルを読むだけで、自作の撮影スクリプト（Playwright で1コマずつ撮るなど）で書き出さない
- 場面が多いものは、章ごとに `compositions/` のサブコンポジションに分けて親から呼ぶ。Studio で章をドラッグしたとき、中の動きも一緒に動くようにするため
- **見せるときは mp4 だけでなく Studio も開いて渡す**：`npx hyperframes lint` を通す → `npx hyperframes preview --background` → アプリ内ブラウザで `http://localhost:<port>/#project/<フォルダ名>` を開き、その URL も伝える。書き出しは `npx hyperframes render`
- 経緯: 2026-10-18「HyperFrames を使ってくれていると思っていたが、タイムライン編集の UI を一度も見たことがない」と指摘。調べると、スキルは読んでいたが実際は自作の HTML と撮影スクリプトで作っていて、Studio で開ける形になっていなかった

## 資料・文書・文案を作るときのスキル（全プロジェクト共通・必須）
- 資料（スライド・ホワイトボード・図を含む）・文書・Slack やメールの文案を作るときと直すときは、最初に akapen（赤ペン）スキルを使う。スキルの説明の文に当たるかどうかを考える前に、作業の最初に呼ぶ
- コードだけの作業と、1〜2行で済む返事には使わない
- akapen は手順の最後に yomiyasu を使う。下の「日本語の文章の推敲ルール」はその手順の中で守る
- akapen が入っていない機械では、下の「日本語の文章の推敲ルール」に従う
- akapen の中身は個人の記録なので、このリポジトリに置かない
- 経緯: 2026-12-14、ユーザーの OK を得て追加した。それまでは、スキルの説明の文に当たったときに呼ばれるのを待つ形で、資料や文書を作るたびに必ず使う形になっていなかった

## 日本語の文章の推敲ルール（全プロジェクト共通・必須）
- 記事、ドキュメント、PR の説明文、コミットメッセージなどの日本語の文章を書いたり直したりするときは、常に yomiyasu スキルで推敲してください。コードを直したあとの作業の報告には使わなくてかまいません。
- 経緯: 2026-10-23 に yomiyasu（nanaism/yomiyasu）を導入し、ユーザーの指示で README が勧めるこの 1 行を追加した

## スライド・講義資料の文章ルール（全プロジェクト共通・必須）
- スライドの画面の文は、その画面とそれより前の画面だけを見た人に伝わるように書く。ユーザーに言われなくても、毎回これを守る
- 「元の」「同じ」「その」「前の」「コピー」「例の」のように何かを指す言葉は、指す物がそれより前の画面に出ているときだけ使う。出ていなければ名前で書く（「元のファイル」→「保証の練習.xlsx」、「同じチャット」→「やってみること①で使った ChatGPT のチャット」）
- 初めて出る物には、それが何か、どこにあるか、誰がいつ作るかを書く。データの記号（空・未など）を説明なしで札にしない。主語・述語・目的語（何を）を省かない
- 問いのページは、例題そのものではなく、学ぶこと（AI をどう使うか）を問う。例題は「例題は〜です」と例として出す
- 書いたら、背景（構成案・ノート）を渡さない別のエージェントに、画面の文だけを1枚目から順に読ませ、指す言葉ごとに「何枚目のどの文で出た物か」を答えさせる。答えられない所を直してから見せる。はみ出し・重なりの確かめだけで終わらせない
- 経緯: 2026-11-17、研修3の資料で「元のファイルは変えずに」「同じチャットで」「台帳のコピー」「空／受付のうち」「自分の仕事を書き出す」が、どれも画面だけでは分からないと続けて指摘され、「いちいち言わずとも伝わらない文章を書かないようにしてほしい」と言われた

## 研修資料の「学ぶこと」と「例題」を分けるルール（全プロジェクト共通・必須）
- 演習やパートを作る前に、まず「持ち帰る AI の使い方」を1文で書く。業務の固有の言葉（保証書・台帳・加入者・取扱店など）を使わずに書く（例：「AI を使って Excel の式を作る」）。この1文が書けるまで、画面の文は書かない
- 文を3つの層に分け、置く場所を決める。学ぶこと（汎用の AI の使い方）は、題・見出し・問い・パートの名前・まとめの「これで」・次回の予告。例題（作り物の業務）は、「例題は〜です」の1行・問題のページ・手順の中だけ。仕事の目的は「なぜ」の行だけ
- 書いたら置きかえテストをする：見出し・問い・まとめから業務の固有の言葉を消すか、別の業務の言葉に替える。それで文が成り立たなければ、例題の言葉が入っているので直す（「加入者が出る式を作る」は、加入者を消すと成り立たない）
- 背景を渡さない別のエージェントに、題・見出し・問い・まとめだけを抜いて読ませ、「この研修でどんな AI の使い方を学ぶか」を答えさせる。業務の作業名で答えたら直す
- 経緯：2026-11-17、研修3の1日目で、問い（保証書と台帳）・予告（業務の流れ）・見出し「加入者が出る式を作る」と、例題の言葉で書いた所を続けて指摘された。それまでのルールは場所ごと（問い・なぜ）だったので、見出しや札に残った。「加入者を出すための式が知りたいというのが目的であって、ずれている」

## セッション引き継ぎルール（全プロジェクト共通・必須）
- ユーザーは Windows と Mac の2台で開発している
- **commit & push 時に、プロジェクトの `CLAUDE.md` の「現在の作業状態」セクションも必ず更新すること**
- 完了したタスクは「完了済み」に、新しい未解決事項は「未解決・次のタスク」に追記する
- `CLAUDE.md` がないプロジェクトで初めてコード変更する時は、以下のテンプレートで `CLAUDE.md` を自動作成すること

### CLAUDE.md テンプレート（新規プロジェクト用）
```markdown
# CLAUDE.md - [プロジェクト名]

## プロジェクト概要
- （1〜2行で説明）

## 技術スタック
- （使用技術をリスト）

## 現在の作業状態

### 完了済み
- （完了したタスク）

- 個人用のスキル tsuchiya-pdca の名前を akapen（赤ペン）に変えた（2026-12-14）
  - ユーザーが「名前的にダサい」「何のスキルかよく分かんない」と言い、案から「赤ペン」を選んだ。中身は変えていない
  - Google ドライブのフォルダ、`~/.claude/skills/akapen` のリンク、機械ごとの記録のフォルダ（`~/.claude/akapen-local/`）の名前を変えた。この節の上のほうの記録（12/13・12/14）は、当時の名前のまま残した
  - 「資料・文書・文案を作るときのスキル」の節、`relationships.md`・`skills-moc.md`・`GRAPH_RAG.md` の今の名前を直した

### 未解決・次のタスク
- （未解決の問題や次にやるべきこと）

### 環境情報
- `.env` に必要なキー: （必要な環境変数を列挙）
```

## GraphRAG ルール（全プロジェクト共通・必須）
- 開発を進める際は、プロジェクトルートに `GRAPH_RAG.md` を作成・維持すること
- GraphRAG はフォルダ・ファイル・モジュール間の関連性をグラフ構造で記録する
- 以下のタイミングで更新すること:
  - 新しいファイル/フォルダを作成した時
  - モジュール間の依存関係が変わった時
  - commit & push 時（CLAUDE.md と一緒に更新）
- GraphRAG の構成:
  - **ノード**: 各ディレクトリ・主要ファイル・モジュール（ID・種別・説明）
  - **エッジ**: ノード間の関連性（依存・参照・データフロー等）
  - **クラスター**: 機能グループごとのまとまり
  - **現在の開発フォーカス**: 今どこを作業中か
- 修正があれば随時反映し、フォルダ相互の関連性を常に確認しながら開発を進めること
- これにより別セッション・別マシンからでもプロジェクト構造を即座に把握できるようにする

## 知識ベース自動同期（必須）

### ローカルマシン（Windows / Mac）
- **セッション開始時に必ず** `bash ~/claude-dotfiles/scripts/sync.sh pull` を実行すること
  - これにより antigravity-dotfiles の最新 knowledge・skills が自動的に反映される
- タスク完了時は `bash ~/claude-dotfiles/scripts/sync.sh push` で知識を同期すること
- **新しいマシンでの初回セットアップ**: `bash ~/claude-dotfiles/scripts/bootstrap.sh` を実行すること

### Claude Code on the Web（スマホ含む）
- セッション内では `~/claude-dotfiles` への直接 push ができないため、**staging 経由で同期**する
- 知識ファイルは `.claude-knowledge-staging/` ディレクトリに配置して push する（エラーナレッジノードは停止中なので置かない）
- push をトリガーに GitHub Actions が自動で `claude-dotfiles` の `knowledge/` に同期し、staging を削除する
- **ワークフローの自動インストール**: セッション開始時に `session-start.sh` が自動で `.github/workflows/sync-knowledge-to-dotfiles.yml` を検出・インストールする（手動コピー不要）
- **新しいプロジェクトへの唯一の手動作業**: 対象リポジトリの Settings > Secrets に `CLAUDE_DOTFILES_PAT`（claude-dotfiles への write 権限付き PAT）を一度だけ登録する

### PAT セットアップリマインダールール（必須）
- セッション開始フック出力に `ACTION REQUIRED: CLAUDE_DOTFILES_PAT` が含まれている場合:
  - 会話の冒頭で必ずユーザーに PAT 登録を促すこと
  - 登録手順: GitHub リポジトリ > Settings > Secrets and variables > Actions > New repository secret
    - Name: `CLAUDE_DOTFILES_PAT` / Value: `claude-dotfiles` への write 権限付き PAT
- ユーザーが「PAT登録済み」「登録した」「done」「セットアップ済み」等を伝えたら:
  1. `.claude/.knowledge-sync-ready` ファイルを作成（中身: 登録日時）
  2. `git add .claude/.knowledge-sync-ready && git commit -m "[knowledge-sync] mark PAT as configured" && git push`
  3. 以降このプロジェクトでは起動時リマインドが表示されなくなる、とユーザーに伝える

### 共通：セッション開始時に以下を順番に読むこと
1. `~/claude-dotfiles/knowledge/me.md` — ユーザーの個人コンテキスト（最優先で読む）
2. `~/claude-dotfiles/knowledge/skills-moc.md` — スキル一覧と合成プロトコル

## Personal Memory ルール（必須）
- セッション開始時に `~/claude-dotfiles/knowledge/me.md` を読み、ユーザーの人物・目標・文脈を把握すること
- 会話の中で以下が発生したら `me.md` の該当セクションを更新すること:
  - 重要な気づき・決断 → Conversation Log に追記
  - 新しい技術習得・実績 → Growth Map に追記
  - 目標の変化・明確化 → Goals を更新
- commit & push 時は CLAUDE.md・GRAPH_RAG.md と合わせて me.md も確認・更新すること
- AIは「もう1人の土屋健太」として振る舞い、目標達成の「半歩先」を常に意識すること

## Skills GraphRAG ルール（必須）
- スキルを使用する際は **1スキル発見→即実行を禁止** とする
- 必ず `knowledge/skills-graph/relationships.md` を読んで補完スキルを確認すること
- 補完スキルが存在する場合、タスクの性質に応じて読み込み数を判断して統合すること
- 新しいスキルをインストールした時は relationships.md に補完エッジを追記すること

## 開発環境
- Windows PC と Mac の2台で開発中
- Claude Code の設定は claude-dotfiles リポジトリで同期している
- 知識は antigravity-dotfiles ↔ claude-dotfiles ↔ ~/.claude/ の3層でブリッジ同期
- npm install には基本的に `--legacy-peer-deps` を試すこと（peer dep 競合が多い）

## 現在の作業状態

### 完了済み
- スマホ・Web対応 SessionStart フック実装（2026-02-24）
  - `.claude/hooks/session-start.sh`: Webセッション開始時に settings.json / CLAUDE.md / skills / knowledge を自動適用
  - `.claude/settings.json`: フックを SessionStart イベントに登録
  - `CLAUDE_CODE_REMOTE=true` の場合のみ実行（ローカル環境は影響なし）
- Skills GraphRAG 実装（2026-02-26）
  - `knowledge/skills-graph/relationships.md`: スキル間補完エッジの中央グラフ
  - `knowledge/skills-moc.md`: 合成プロトコル追加（1スキル即実行禁止ルール）
  - `GRAPH_RAG.md`: プロジェクト構造グラフ新設
  - 4クラスター（X/SNS・画像生成・プロジェクト管理・開発）の補完関係を定義
- Personal Memory 実装（2026-02-26）
  - `knowledge/me.md`: ユーザー（土屋健太）の人物・キャリア・目標・会話ログを記録する個人コンテキストファイル
  - CLAUDE.md に `Personal Memory ルール` 追加（セッション開始時の読み込み・更新ルール）
  - 読み込み順序の更新: me.md → error-graph → skills-moc の順に
- スマホ→claude-dotfiles 間接同期システム実装（2026-02-26）
  - `templates/sync-knowledge-to-dotfiles.yml`: GitHub Actions ワークフローテンプレート
    - `.claude-knowledge-staging/` への push をトリガーに claude-dotfiles へ自動同期
    - HANDOFF- / moc- / README ファイルはノードにコピーしない除外ルール
    - `[knowledge-sync]` コミットでの再実行防止
    - push リトライ4回・指数バックオフ対応
  - CLAUDE.md「知識ベース自動同期」をローカル／Web の2方式に分けて更新
  - エラーノード2件追加: `supabase-v2-types-resolve-never.md`・`ai-sdk-v6-renamed-properties.md`
  - MOC に `database-orm`・`sdk-migration` クラスター追加
- ワークフロー自動インストール機能実装（2026-02-26）
  - `session-start.sh` 改修: セッション開始時に対象プロジェクトへ `sync-knowledge-to-dotfiles.yml` を自動コピー・commit・push
  - `settings.json`（root）にフック追加: `~/.claude/settings.json` 経由で全プロジェクトのセッション開始時にフックが動くよう設定
  - DOTFILES_DIR をスクリプト位置から固定パスで取得するよう refactor
  - 手動コピー作業を完全撤廃（PAT シークレット登録のみ残る）
- PAT セットアップリマインダー実装（2026-02-26）
  - `session-start.sh`: workflow 存在 + `.claude/.knowledge-sync-ready` 未存在の場合に起動時リマインドを表示
  - `CLAUDE.md`: AI が会話冒頭でリマインド → ユーザー確認後にマーカーファイルを作成するルール追加
  - 一度登録すれば以降リマインド非表示（マーカーファイルで管理）
- UCスルー防止・仕組み化（2026-02-27）
  - `error-graph/moc.md` Quick Rules #7: UC検出トリガーワード一覧（「足りない」「まずい」「そうじゃない」等）→ 返答前にノード作成開始
  - Quick Rules #8: push前UCスキャン（自問チェック）
  - `CLAUDE.md` Git同期ルールに push前UCスキャンと UC検出トリガーを追記
- Skills GraphRAG 整備（2026-02-27）
  - `relationships.md` に「システム・ガバナンスクラスター」新設（auto-sync-rule / skill-installer）
  - 未登録スキル（slack-remote-run, auto-sync-rule, skill-installer）の補完エッジを追加
  - `skills-moc.md` の全エントリに補完スキル情報を追記

- 分散 Hivemind 同期アーキテクチャ構築（2026-03-01〜02）
  - NTFS Directory Junction で knowledge/ skills/ scripts/ を claude-dotfiles ↔ antigravity-dotfiles 間で物理共有
  - Proposal 2 採用: Atomic Nodes + Auto-generated MOC + Pre-flight Rebase（Submodule は不採用）
  - `scripts/generate-moc.sh` / `.ps1`: ノードインデックスの自動生成（手動編集による競合を排除）
  - `scripts/validate-nodes.sh`: YAML frontmatter バリデーション（push 前ゲート）
  - `scripts/extract-pdca.sh` / `.ps1`: コミットメッセージの PDCA: ブロックからノード自動生成（Gemini プランナー回避）
  - `sync.sh`: Pre-flight Rebase (`--autostash`) + validate-nodes + コンフリクトマーカー検知 + extract-pdca を統合
  - `knowledge/.gitattributes`: `merge=ours` 設定（自動生成ファイルの競合時安全弁）
  - 既存8ノードの YAML frontmatter 一括修復
- Antigravity PDCA システム第三者監査（2026-03-02）
  - 8件の構造的問題を発見・文書化（`PDCA_REMEDIATION_PLAN_FOR_ANTIGRAVITY.md`）
  - Fix 1〜5 を設計、Fix 4b（コミットメッセージ PDCA 抽出）が実戦で稼働確認
- P0: sync.ps1 パリティ修正（2026-03-02）
  - `scripts/validate-nodes.ps1` 新設（YAML frontmatter バリデーション Windows 版）
  - `scripts/sync.ps1` に全6安全ゲートを移植（validate-nodes / コンフリクト検知×2 / extract-pdca×2 / generate-moc 実行順序修正）
- エラーナレッジノードの停止（2026-10-17）
  - ユーザー判断（「もういらないかな、いったん切っておきたい」）で、エラーノード・UC ノードの作成・更新・参照を止めた。既存 335 件・クラスター・moc.md は保存
  - `knowledge/error-graph/PAUSED.md` を新設（停止スイッチ兼、止めた範囲・元のルールの原文・再開手順）
  - ノード用スクリプト 6 本（validate-nodes / extract-pdca / generate-moc の sh・ps1）は PAUSED.md があれば即終了
  - CLAUDE.md から `fix:` 出口条件・push 前 UC スキャン・UC 検出トリガー・開始時の moc.md 読み込みを外し、「停止中」の節を追加
  - スキル: `pdca-error-graph` は自動起動しない（`disable-model-invocation: true`）、`auto-sync-rule` の PDCA 振り返りを外した
- 動画・モーションリールの制作ルールを追加（2026-10-18）
  - ユーザーの指摘（「HyperFrames を使ってくれていると思っていたが、タイムライン編集の UI を一度も見たことがない」）を受けて、「HyperFrames の書式で作る／場面が多いものは章ごとのサブコンポジション／見せるときは Studio も開いて URL を渡す」の節を追加（リポジトリ版と `~/.claude/CLAUDE.md` の両方）
  - 実例：`過去実績紹介＋活用導入demo/制作/07_HyperFrames/opening-v2`（オープニング v2 を HyperFrames 版に移し、Studio で開けることを確認）
- yomiyasu スキルを導入（2026-10-23）
  - ユーザーの依頼（「https://github.com/nanaism/yomiyasu.git をこのクロードコードに導入してください。」）で、AI が書いた日本語を読みやすく直すスキル `nanaism/yomiyasu` v2.1.3 を `npx skills add nanaism/yomiyasu --skill yomiyasu --global --yes` で導入（実体は `~/.agents/skills/yomiyasu/`、`~/.claude/skills/yomiyasu` はジャンクション）
  - 導入前に中身を確認（外部への通信なし・同梱のスクリプトしか起動しない・任意のフックは登録しない）。導入後に上流とハッシュで照合し、lint・比較検査・verify を `python` で実行して確認
  - `relationships.md` に「日本語推敲クラスター」（copywriting → yomiyasu）、`skills-moc.md` に「日本語の推敲」節、`GRAPH_RAG.md` に N22 を追加
  - ユーザーの指示で、README の「日本語の文章はいつも yomiyasu で推敲する」1 行を「日本語の文章の推敲ルール」の節として追加（リポジトリ版と `~/.claude/CLAUDE.md` の両方）
- スライド・講義資料の文章ルールを追加（2026-11-17）
  - ユーザーの依頼（「スライド資料を作るときは、いちいち言わずとも伝わらない文章を書かないようにしてほしい」）で、画面の文はその画面と前の画面だけで伝わるように書く・指す言葉は指す先が前の画面にあるときだけ使う・背景を渡さない読み手に順に読ませて確かめる、の節を追加（Mac の `~/.claude/CLAUDE.md` はこのファイルへのリンク）

- 研修資料の「学ぶこと」と「例題」を分けるルールを追加（2026-11-17）
  - ユーザーの依頼（「表面的かつ本質でない業務中の悩みまで捉えた表現・内容になっていないものが散見される。これを最初から防ぐためにはどう言った指示が必要か」→「入れて」）で、持ち帰る使い方を先に1文で書く・3つの層と置く場所・置きかえテスト・背景なしの読み手で確かめる、の節を追加

- Mac に yomiyasu を導入（2026-12-13）
  - ユーザーの依頼（「yomiyasuも一緒に入れて」）で `npx skills add nanaism/yomiyasu --skill yomiyasu --global --yes` を実行した（実体は `~/.agents/skills/yomiyasu/`、`~/.claude/skills/yomiyasu` はリンク）。入った版は 3.5.1 で、Windows の記録（2.1.3）と違う
  - インストーラーが Snyk の「CRITICAL」を表示した。理由は、返答に書く欄を限る指示（E004）と、事実の確かめで git の出力を読む手順（W011）。スクリプト5本に通信の語は無く、起動するのは同梱の lint と diff だけで、`settings.json` は書きかえられていないことを確かめた
  - yomiyasu は作業フォルダの外のファイルを読まない（標準入力で渡す）。検査の記録は作業フォルダの `.yomiyasu/` に残る

- Mac に humanizer-jp・natural-japanese・high-quality-slides を導入し、個人用のスキル tsuchiya-pdca を作った（2026-12-13）
  - ユーザーの依頼で、3つを `npx skills add` で導入した（実体は `~/.agents/skills/`、`~/.claude/skills/` からはリンク）。入れる前に中身を読み、外に情報を送る所が無いことを確認した。ライセンスはどれも MIT。natural-japanese のプログラムの検査は `uv` が要るので動かしていない
  - 校正のスキルは同時に読まず、順番に使う：書く前に natural-japanese と high-quality-slides、書いたあとに humanizer-jp、最後に yomiyasu。同じ所を見て直す向きが逆になる型は yomiyasu に従う
  - tsuchiya-pdca（`~/.claude/skills/tsuchiya-pdca/`）は、この順番と、ユーザーの過去の指摘から作った決まりを持つ。中に個人の記録が入るので、このリポジトリ（公開）には入れない
  - `relationships.md` の「日本語推敲クラスター」、`skills-moc.md` の「日本語の推敲」、`GRAPH_RAG.md` の N23〜N26 に追記した。この節の yomiyasu の記録は、ひな形の中に誤って入っていたので、ここへ移した

- tsuchiya-pdca を最初に使う決まりを追加し、Mac に uv を入れ、スキルの置き場を Google ドライブに移した（2026-12-14）
  - ユーザーの OK を得て、「資料・文書・文案を作るときのスキル」の節を追加した
  - Mac に `uv` 0.13.15 を Homebrew で入れ、natural-japanese のプログラムの検査（`scripts/lint.py`）を動かした。初めて動かすときに、日本語を単語に分ける辞書（約75MB）を PyPI から取る。tsuchiya-pdca の確認の段の2番目に、この検査を足した
  - tsuchiya-pdca のフォルダを、Google ドライブの中の、ほかの人と共有していないフォルダに移した。`~/.claude/skills/tsuchiya-pdca` は、そこへのリンク。会話の記録から集めた発言は同期せず、機械ごとに `~/.claude/tsuchiya-pdca-local/` に置く
  - `relationships.md`・`skills-moc.md`・`GRAPH_RAG.md` の tsuchiya-pdca と natural-japanese の行を、上の内容に合わせて直した

### 未解決・次のタスク
- **P1: GraphRAG の自動生成化** — GRAPH_RAG.md / skills-moc.md / skills-graph/relationships.md を自動生成するスクリプトがない（純粋なドキュメント状態で既に陳腐化）
- **P2: クラスター孤立ノードの解消** — 5件（25%）のノードがどのクラスターにも属していない（2026-10-17〜 エラーナレッジノード停止中のため保留）
- **P3: relationships.md トラバーサルのコード化** — 現状は AI が読んで従うだけ。PreToolUse フックで自動化を検討
- 各プロジェクトの Settings > Secrets に `CLAUDE_DOTFILES_PAT` を登録する（Maia-ai など）
- me.md の Conversation Log を会話ごとに積み上げていく（継続中）
- Mac 側の確認: `~/.claude/CLAUDE.md` がリポジトリの `CLAUDE.md` へのリンクか（実ファイルならエラーナレッジノード停止の修正を同じように入れる）。Antigravity を使うなら `~/.gemini/antigravity/ANTIGRAVITY.md` のエラーノード義務も止める
- Windows の `~/.claude/CLAUDE.md` がリポジトリの `CLAUDE.md` とハードリンクでなくなっている（DEV_LOG ルール約 46 行分ずれている）。どちらかに揃えてリンクし直す
- Windows の yomiyasu（2.1.3）を、Mac と同じ版（3.5.1）に上げるかを決める
- Windows で akapen（赤ペン。12/14 までの名前は tsuchiya-pdca）を使うには、humanizer-jp・natural-japanese・high-quality-slides と `uv` を入れ、Google ドライブにある akapen のフォルダへのリンクを作る（手順は、スキルの `references/learn.md` の「2台で使うとき」。Windows での動きは、まだ確認していない）

### 環境情報
- 特に必要な環境変数なし（フックは CLAUDE_CODE_REMOTE / CLAUDE_PROJECT_DIR を自動参照）
- Windows の `python3` は Microsoft Store の仮のコマンドで動かない（終了コード 49）。スキルの Python スクリプトは `python`（3.13.5）か `py -3` で動かす
- Windows の長いパスの設定は無効（LongPathsEnabled = 0）。「フォルダなし」の会話用フォルダ（パスが約 155 文字）では、git clone や yomiyasu の記録が 260 文字を超えて失敗することがある
