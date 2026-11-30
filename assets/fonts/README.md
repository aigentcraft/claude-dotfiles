# 字体の置き場（全プロジェクト共通）

資料（スライド・図のページ・設計書・公開ページ）を作る前に、ここを読む。

## 経緯と決まり

- 2026-11-17、土屋さんから「字体がいかにもClaudeで作ったっぽくて嫌。他の字体がいい」と指摘があった。そのとき使っていたのは、見出し＝Dela Gothic One、本文＝Zen Kaku Gothic New（Betterbound様の設計書・確認マップ）。
- **見出しに Dela Gothic One、本文に Zen Kaku Gothic New の組み合わせは、土屋さんが選び直すまで新しい資料に使わない。**
- **土屋さんが選んだ字体（2026-11-17）：ヒラギノ角ゴシック。見出しも本文もこれにする。** 見出し＝W8（CSSでは `font-weight:800`）、本文＝W3（`font-weight:300`）、本文の中の強調＝W7（`700`）。
  - 書き方：`font-family:'Hiragino Sans','Hiragino Kaku Gothic ProN','BIZ UDPGothic','Meiryo',sans-serif;`。Google Fonts の `<link>` は要らない。
  - 本文を300にすると、`<b>` と `<strong>` は標準のままでは400にしかならない（`bolder` の決まり）。`b,strong{font-weight:700}` を必ず書く。
  - ヒラギノは Mac と iPhone にしか入っていない。Windows では BIZ UDPゴシック（なければメイリオ）、アンドロイドでは端末の標準のゴシックで出る。Windows で作るPowerPointなど、ヒラギノが使えない場面では土屋さんに聞く。
  - 見本の組み合わせの案の1番（「ヒラギノ角ゴシックだけ」）。ほかの字体を使うのは、土屋さんがその資料で指定したときだけ。

## 見本

- 見本ページ：`font-samples.html`（このフォルダ）。公開ページ：https://claude.ai/artifact/VvQZDUTpFUmRmrJf6bqv63 （土屋さんだけが開ける）
- 作り直す：`python3 make_font_samples.py <出力先.html>`。見本に使う文字だけを Google Fonts から読む（`text=`）ので、見本の文を変えたら作り直す。
- 34この内わけ：Google Fonts 31こ、Macに入っている字体3こ（ヒラギノ角ゴシック・ヒラギノ明朝・ヒラギノ丸ゴ）。

## 一覧（太さは 2026-11-17 に Google Fonts の一覧で確かめた）

| 仲間 | 名前 | CSSの名前 | 太さ |
|---|---|---|---|
| ゴシック | Noto Sans JP | `'Noto Sans JP'` | 100〜900 |
| ゴシック | LINE Seed JP | `'LINE Seed JP'` | 100・400・700・800 |
| ゴシック | M PLUS 2 | `'M PLUS 2'` | 100〜900 |
| ゴシック | M PLUS 1p | `'M PLUS 1p'` | 100・300・400・500・700・800・900 |
| ゴシック | IBM Plex Sans JP | `'IBM Plex Sans JP'` | 100〜700 |
| ゴシック | BIZ UDPGothic | `'BIZ UDPGothic'` | 400・700 |
| ゴシック | Murecho | `'Murecho'` | 100〜900 |
| ゴシック | Zen Kaku Gothic Antique | `'Zen Kaku Gothic Antique'` | 300・400・500・700・900 |
| ゴシック | Zen Kaku Gothic New（2026-11-17までの本文） | `'Zen Kaku Gothic New'` | 300・400・500・700・900 |
| 明朝 | Shippori Mincho B1 | `'Shippori Mincho B1'` | 400〜800 |
| 明朝 | Zen Old Mincho | `'Zen Old Mincho'` | 400・500・600・700・900 |
| 明朝 | Noto Serif JP | `'Noto Serif JP'` | 200〜900 |
| 明朝 | BIZ UDPMincho | `'BIZ UDPMincho'` | 400・700 |
| 明朝 | Kaisei Opti | `'Kaisei Opti'` | 400・500・700 |
| 明朝 | Zen Antique | `'Zen Antique'` | 400 |
| 丸ゴシック | Zen Maru Gothic | `'Zen Maru Gothic'` | 300・400・500・700・900 |
| 丸ゴシック | M PLUS Rounded 1c | `'M PLUS Rounded 1c'` | 100・300・400・500・700・800・900 |
| 丸ゴシック | Kiwi Maru | `'Kiwi Maru'` | 300・400・500 |
| 手書きに近い | Klee One | `'Klee One'` | 400・600 |
| 手書きに近い | Zen Kurenaido／Yomogi／Yusei Magic | 名前のまま | 400 |
| 見出し専用 | Dela Gothic One（2026-11-17までの見出し）／RocknRoll One／Reggae One／Mochiy Pop One／Stick／DotGothic16／Rampart One／Potta One／WDXL Lubrifont JP N | 名前のまま | 400 |
| Macに入っている | ヒラギノ角ゴシック | `'Hiragino Sans','Hiragino Kaku Gothic ProN'` | W0〜W9（CSSでは100〜900） |
| Macに入っている | ヒラギノ明朝 | `'Hiragino Mincho ProN'` | W3・W6 |
| Macに入っている | ヒラギノ丸ゴ | `'Hiragino Maru Gothic ProN'` | W4 |

## 使い方

- **公開ページ（Artifact）・HTMLのスライド**：Google Fonts の字体は `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=LINE+Seed+JP:wght@400;800&display=swap">` の形で読む。ダウンロードは要らない。Artifact が外から読める字体は Google Fonts だけ（ほかは data URI で埋めこむ）。必ず代わりの字体を並べて書く（例：`'LINE Seed JP','Hiragino Sans','Yu Gothic',sans-serif`）。
- **Macに入っている字体**：このMacから画面共有するスライドなら、そのまま出る。Windows・アンドロイドで開くと別の字体に変わる（iPhoneにはヒラギノ角ゴシックと明朝がある）。Windows機（土屋さんは2台で開発）にはヒラギノはない。
- **ネットにつながない発表・PowerPoint**：字体のファイルが要る。選ばれた字体だけを `files/<字体名>/` にダウンロードし、ライセンスのファイルも一緒に置いて、下の表に書く。

## ダウンロードしたファイル

まだない（2026-11-17 時点）。Google Fonts の説明では、配られている字体は商用の資料にも無料で使える。字体ごとのライセンスは、ダウンロードするときに確かめてここに書く。

| 字体 | 置き場 | ライセンス | 取った日 |
|---|---|---|---|
| （まだない） | | | |
