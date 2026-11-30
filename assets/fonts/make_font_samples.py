# 字体の見本ページを作る。使い方: python3 make_font_samples.py <出力先.html>
# 見本に使う文字だけを Google Fonts から読む（text=）ので、見本の文を変えたら作り直す。
import json, sys, urllib.parse

# id, 名前（画面に出す）, CSSの名前, 見出しの太さ, 本文の太さ, 仲間, 向き, 一言, src(g=Google Fonts / mac)
F = [
 ("noto","Noto Sans JP","'Noto Sans JP'",900,400,"gothic","見出し・本文","定番のゴシック。どの端末でも同じ形で出る","g"),
 ("lineseed","LINE Seed JP","'LINE Seed JP'",800,400,"gothic","見出し・本文","LINEの字体。丸みがあり、線がはっきりしている","g"),
 ("mplus2","M PLUS 2","'M PLUS 2'",900,400,"gothic","見出し・本文","直線が多く、すっきりしている","g"),
 ("mplus1p","M PLUS 1p","'M PLUS 1p'",900,400,"gothic","見出し・本文","かなが大きめで、やわらかい","g"),
 ("plex","IBM Plex Sans JP","'IBM Plex Sans JP'",700,400,"gothic","見出し・本文","かっちりしている。いちばん太くても700","g"),
 ("bizudp","BIZ UDPGothic","'BIZ UDPGothic'",700,400,"gothic","本文・見出し","読みまちがえにくさを優先した字体（UD）","g"),
 ("murecho","Murecho","'Murecho'",900,400,"gothic","見出し・本文","太い見出しが力強い","g"),
 ("zenantique","Zen Kaku Gothic Antique","'Zen Kaku Gothic Antique'",900,400,"gothic","見出し・本文","今の本文の字体のきょうだい。かなが少し古風","g"),
 ("zennew","Zen Kaku Gothic New（今の本文）","'Zen Kaku Gothic New'",900,400,"gothic","見出し・本文","今の資料の本文に使っている字体","g"),
 ("hirakaku","ヒラギノ角ゴシック","'Hiragino Sans','Hiragino Kaku Gothic ProN'",800,300,"mac","見出し・本文","Macの標準。日本の資料で見慣れた、端正な形","mac"),
 ("shippori","Shippori Mincho B1","'Shippori Mincho B1'",800,400,"mincho","見出し・本文","活字らしい、上品な明朝","g"),
 ("zenold","Zen Old Mincho","'Zen Old Mincho'",900,400,"mincho","見出し・本文","太い明朝の見出しが使える","g"),
 ("notoserif","Noto Serif JP","'Noto Serif JP'",900,400,"mincho","見出し・本文","定番の明朝","g"),
 ("bizudm","BIZ UDPMincho","'BIZ UDPMincho'",700,400,"mincho","本文・見出し","読みやすさを優先した明朝（UD）","g"),
 ("kaisei","Kaisei Opti","'Kaisei Opti'",700,400,"mincho","見出し","やわらかい明朝","g"),
 ("zenanti","Zen Antique","'Zen Antique'",400,400,"mincho","見出し","太さは1つ。辞書の見出しのような形","g"),
 ("hiramin","ヒラギノ明朝","'Hiragino Mincho ProN'",600,300,"mac","見出し・本文","Macの標準の明朝","mac"),
 ("zenmaru","Zen Maru Gothic","'Zen Maru Gothic'",900,400,"maru","見出し・本文","角が丸く、やわらかい","g"),
 ("mplusr","M PLUS Rounded 1c","'M PLUS Rounded 1c'",900,400,"maru","見出し・本文","丸ゴシックの定番","g"),
 ("kiwi","Kiwi Maru","'Kiwi Maru'",500,400,"maru","本文・見出し","細めで、やさしい","g"),
 ("hiramaru","ヒラギノ丸ゴ","'Hiragino Maru Gothic ProN'",400,400,"mac","本文・見出し","Macの標準の丸ゴシック。太さは1つ","mac"),
 ("klee","Klee One","'Klee One'",600,400,"hand","見出し・本文","教科書の手書きに近い","g"),
 ("kurenaido","Zen Kurenaido","'Zen Kurenaido'",400,400,"hand","見出し","ペンで書いたような字","g"),
 ("yomogi","Yomogi","'Yomogi'",400,400,"hand","見出し","手書きのメモのような字","g"),
 ("yusei","Yusei Magic","'Yusei Magic'",400,400,"hand","見出し","マーカーで書いたような字","g"),
 ("dela","Dela Gothic One（今の見出し）","'Dela Gothic One'",400,400,"display","見出しだけ","今の資料の見出しに使っている字体","g"),
 ("rocknroll","RocknRoll One","'RocknRoll One'",400,400,"display","見出しだけ","丸くて太い","g"),
 ("reggae","Reggae One","'Reggae One'",400,400,"display","見出しだけ","筆で勢いよく書いたような形","g"),
 ("mochiy","Mochiy Pop One","'Mochiy Pop One'",400,400,"display","見出しだけ","ポップで親しみやすい","g"),
 ("stick","Stick","'Stick'",400,400,"display","見出しだけ","まっすぐな棒で組んだような形","g"),
 ("dot","DotGothic16","'DotGothic16'",400,400,"display","見出しだけ","昔のゲーム画面のようなドットの字","g"),
 ("rampart","Rampart One","'Rampart One'",400,400,"display","見出しだけ","立体の白抜き","g"),
 ("potta","Potta One","'Potta One'",400,400,"display","見出しだけ","太い筆のような形","g"),
 ("wdxl","WDXL Lubrifont JP N","'WDXL Lubrifont JP N'",400,400,"display","見出しだけ","縦長で細い。2025年に加わった字体","g"),
]
GROUPS = [("gothic","ゴシック","くせが少ない。見出しにも本文にも使える"),("mincho","明朝","落ち着いて見える。見出しだけ明朝にする使い方もある"),
          ("maru","丸ゴシック","やわらかく見える"),("hand","手書きに近い字","親しみが出る。長い文には向かない"),
          ("display","見出し専用","形の個性が強い。本文には使えない"),("mac","このMacに入っている字体","ダウンロードもリンクも要らない。このMacとiPhoneでだけ、この形で出る")]
# 組み合わせの案（見出し, 本文, 一言）
COMBOS = [
 ("hirakaku","hirakaku","ヒラギノ角ゴシックだけ","端正で見慣れた形。このMacから画面共有するスライド向き"),
 ("lineseed","lineseed","LINE Seed JPだけ","はっきりしていて、今の画面らしい"),
 ("mplus2","mplus2","M PLUS 2だけ","すっきりして、線がまっすぐ"),
 ("noto","noto","Noto Sans JPだけ","定番。どの端末でも同じ"),
 ("shippori","bizudp","見出しだけ明朝","見出し＝Shippori Mincho B1、本文＝BIZ UDPGothic。落ち着いて見える"),
 ("zenmaru","zenmaru","Zen Maru Gothicだけ","やわらかい"),
 ("plex","plex","IBM Plex Sans JPだけ","かっちりして、技術の資料らしい"),
 ("klee","bizudp","見出しだけ手書きに近い字","見出し＝Klee One、本文＝BIZ UDPGothic。親しみが出る"),
 ("dela","zennew","今の組み合わせ","見出し＝Dela Gothic One、本文＝Zen Kaku Gothic New（比べる用）"),
]
S = {"q":"昨日、コピーして貼ったのは何回？","lab":"第1回 1. イントロダクション","h":"AIエージェントなら2手：頼む・確かめる",
     "b":"送る前に、人が確かめます。資料にないことは【要確認】と書かせます。","k1":"頼む","k2":"確かめる",
     "ch":"12/11に、この2つを動かす","cb":"AIエージェントは、フォルダの資料を自分で開いて読み合わせ、結果をファイルに書きます。","cl":"Claude Code 0123456789"}
chars = "".join(sorted(set("".join(S.values()))))
fams = "&".join("family=" + urllib.parse.quote_plus(f[2].strip("'")) + ":wght@" + ";".join(str(w) for w in sorted({f[4], f[3]})) for f in F if f[8]=="g")
url = "https://fonts.googleapis.com/css2?" + fams + "&text=" + urllib.parse.quote(chars) + "&display=swap"

data = json.dumps({"F":[dict(zip(["id","name","css","hw","bw","g","role","note","src"],f)) for f in F],"G":GROUPS,"C":COMBOS,"S":S}, ensure_ascii=False)

HTML = r'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>字体の見本</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="__URL__">
<style>
/* 構成：上に「スライドに当てて見る」大きい見本。その下に組み合わせの案、仲間ごとの一覧、使い方。画面の部品の字は端末の標準の字体にして、見本の字体だけが目立つようにする */
:root{
  --bg:#f3f4f6; --card:#ffffff; --ink:#15181e; --sub:#5c6470; --line:#d7dbe2; --faint:#e9ecf1;
  --accent:#1f5fd0; --navy:#1b2750; --teal:#11887c; --orange:#df5a2c; --slide:#ffffff; --slideink:#15181e;
  --ui:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Yu Gothic UI","Meiryo",system-ui,sans-serif;
  --hf:'Hiragino Sans','Hiragino Kaku Gothic ProN'; --hw:800; --bf:'Hiragino Sans','Hiragino Kaku Gothic ProN'; --bw:300;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#121419; --card:#1b1e25; --ink:#e9ecf2; --sub:#9aa3b2; --line:#2d323c; --faint:#242831; --accent:#7aa7f5; color-scheme:dark;
}}
:root[data-theme="dark"]{ --bg:#121419; --card:#1b1e25; --ink:#e9ecf2; --sub:#9aa3b2; --line:#2d323c; --faint:#242831; --accent:#7aa7f5; color-scheme:dark; }
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font-family:var(--ui);font-size:14.5px;line-height:1.65;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:24px 64px}
.wrap{max-width:1160px;margin:0 auto;display:flex;flex-direction:column;gap:44px}
h1,h2,h3{margin:0;line-height:1.35;text-wrap:balance}
h1{font-size:clamp(24px,3.4vw,32px)} h2{font-size:clamp(18px,2.3vw,22px)}
.lead{color:var(--sub);margin:6px 0 0;max-width:70ch}
section{display:flex;flex-direction:column;gap:14px}
.eyebrow{font-size:12px;letter-spacing:.1em;color:var(--sub);font-weight:700}

/* スライドの見本。字体は --hf --hw --bf --bw で決まる */
.slides{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.sl{aspect-ratio:16/9;border-radius:10px;border:1px solid var(--line);position:relative;overflow:hidden;container-type:inline-size;max-width:100%}
.sl .lab{position:absolute;left:4cqw;top:3.2cqw;font-family:var(--bf),sans-serif;font-weight:var(--bw);font-size:2.5cqw;opacity:.7}
.sl .in{position:absolute;inset:0}
.sl.q{background:var(--navy);color:#fff}
.sl.q .in{display:grid;place-items:center;padding:6cqw}
.sl.q .big{font-family:var(--hf),sans-serif;font-weight:var(--hw);font-size:7.2cqw;line-height:1.3;text-align:center}
.sl.p{background:var(--slide);color:var(--slideink)}
.sl.p .in{display:grid;grid-template-rows:1fr auto;gap:2cqw;padding:9cqw 5cqw 5cqw}
.sl.p .pic{display:flex;align-items:center;justify-content:center;gap:3cqw}
.sl.p .bx{font-family:var(--bf),sans-serif;font-weight:700;font-size:3.6cqw;color:#fff;padding:2cqw 4cqw;border-radius:1.6cqw}
.sl.p .bx.a{background:var(--teal)} .sl.p .bx.b{background:var(--orange)}
.sl.p .ar{font-size:4cqw;color:#8b93a1}
.sl.p .big{font-family:var(--hf),sans-serif;font-weight:var(--hw);font-size:5.2cqw;line-height:1.3}
.sl.p .txt{font-family:var(--bf),sans-serif;font-weight:var(--bw);font-size:2.9cqw;line-height:1.7;margin-top:1.2cqw}

.picker{display:flex;flex-wrap:wrap;gap:12px;align-items:end;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.picker label{display:flex;flex-direction:column;gap:3px;font-size:12px;font-weight:700;color:var(--sub)}
select,button{font:inherit}
select{padding:6px 8px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink);min-width:220px;max-width:100%}
.now{font-size:13px;color:var(--sub)}
.now b{color:var(--ink)}
button{cursor:pointer;border:1.5px solid var(--line);background:var(--card);color:var(--ink);border-radius:8px;padding:4px 10px;font-size:12.5px;font-weight:700}
button:hover{border-color:var(--accent);color:var(--accent)}
button:focus-visible,select:focus-visible{outline:3px solid var(--accent);outline-offset:2px}

.combos{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.combo{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:8px;min-width:0}
.combo .slides{gap:6px}
.combo b{font-size:14px}
.combo span{font-size:12.5px;color:var(--sub)}
.combo button{align-self:flex-start}
.combo.cur{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent) inset}

.grp-h{display:flex;flex-wrap:wrap;gap:10px;align-items:baseline;border-top:2px solid var(--ink);padding-top:10px;margin-top:8px}
.grp-h span{font-size:12.5px;color:var(--sub)}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.fc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:6px;min-width:0}
.fc-top{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.fc-top b{font-size:13.5px}
.tag{font-size:11px;font-weight:700;padding:0 7px;border-radius:4px;background:var(--faint);color:var(--ink);white-space:nowrap}
.tag.mac{background:var(--accent);color:#fff}
.fc .sh{font-size:clamp(20px,2.6vw,27px);line-height:1.35;overflow-wrap:anywhere}
.fc .sb{font-size:15px;line-height:1.75}
.fc .sn{font-size:15px;color:var(--sub)}
.fc .note{font-size:12.5px;color:var(--sub)}
.fc .acts{display:flex;gap:6px;flex-wrap:wrap;margin-top:2px}

.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;min-width:560px;background:var(--card);border:1px solid var(--line);border-radius:12px;font-size:13.5px}
th,td{padding:9px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
tr:last-child td{border-bottom:none}
thead th{background:var(--faint);font-size:12px;color:var(--sub)}
footer{font-size:12px;color:var(--sub);border-top:1px solid var(--line);padding-top:12px}
@media (max-width:620px){.slides.main{grid-template-columns:1fr}.combos,.cards{grid-template-columns:1fr}}
</style>

<div class="wrap">
  <header>
    <div class="eyebrow">2026-11-17 ／ 研修と発表の資料用</div>
    <h1>字体の見本</h1>
    <p class="lead">日本語が使える字体を35こ並べました。同じ文を、それぞれの字体で出しています。上の2枚のスライドに当てて、見比べられます。</p>
  </header>

  <section aria-labelledby="h-try">
    <h2 id="h-try">スライドに当てて見る</h2>
    <div class="picker">
      <label for="selH">見出しの字体<select id="selH"></select></label>
      <label for="selB">本文の字体<select id="selB"></select></label>
      <div class="now" id="now"></div>
    </div>
    <div class="slides main" id="mainSlides"></div>
  </section>

  <section aria-labelledby="h-combo">
    <div><h2 id="h-combo">組み合わせの案</h2><p class="lead">見出しと本文の組み合わせを9つ作りました。最後の1つは、今の資料の組み合わせです。</p></div>
    <div class="combos" id="combos"></div>
  </section>

  <section aria-labelledby="h-list">
    <div><h2 id="h-list">字体の一覧</h2><p class="lead">大きい行が見出しの太さ、その下が本文の太さです。</p></div>
    <div id="list"></div>
  </section>

  <section aria-labelledby="h-use">
    <h2 id="h-use">使うときに要るもの</h2>
    <div class="scroll"><table>
      <thead><tr><th>字体</th><th>公開ページ・HTMLのスライド</th><th>ネットにつながない発表・PowerPoint</th></tr></thead>
      <tbody>
        <tr><td><b>Google Fonts の字体</b>（32こ）</td><td>ダウンロードは要らない。ページを開いたときにネットから読む</td><td>字体のファイルが要る。選んだものをダウンロードして、共通の置き場に入れる</td></tr>
        <tr><td><b>このMacに入っている字体</b>（ヒラギノの3つ）</td><td>このMacから画面共有するなら、そのまま出る。Windowsやアンドロイドで開くと、別の字体に変わる</td><td>このMacならそのまま使える。Windowsには入っていない</td></tr>
      </tbody>
    </table></div>
    <p class="lead">Google Fonts の説明では、配られている字体は商用の資料にも無料で使えます。字体ごとのライセンスは、ファイルをダウンロードするときに確かめて、置き場に記録します。</p>
  </section>

  <footer>太さは Google Fonts の一覧（2026-11-17に取得）で確かめたものです。ヒラギノの字体は、このMacの /System/Library/Fonts にあることを確かめました。字体の印象を書いた一言は、作った側の見立てです。</footer>
</div>

<script>
(function(){
var D = __DATA__;
var byId = {}; D.F.forEach(function(f){ byId[f.id]=f; });
var S = D.S, cur = {h:"hirakaku", b:"hirakaku"};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function slideHTML(){
  return '<div class="sl q"><span class="lab">'+esc(S.lab)+'</span><div class="in"><div class="big">'+esc(S.q)+'</div></div></div>'+
         '<div class="sl p"><span class="lab">'+esc(S.lab)+'</span><div class="in"><div class="pic"><span class="bx a">'+esc(S.k1)+'</span><span class="ar">→</span><span class="bx b">'+esc(S.k2)+'</span></div>'+
         '<div><div class="big">'+esc(S.h)+'</div><div class="txt">'+esc(S.b)+'</div></div></div></div>';
}
function vars(h,b){ var H=byId[h], B=byId[b]; return "--hf:"+H.css+";--hw:"+H.hw+";--bf:"+B.css+";--bw:"+B.bw; }
var main = document.getElementById("mainSlides"); main.innerHTML = slideHTML();
var selH = document.getElementById("selH"), selB = document.getElementById("selB");
function opts(){ return D.G.map(function(g){ return '<optgroup label="'+esc(g[1])+'">'+D.F.filter(function(f){return f.g===g[0];}).map(function(f){return '<option value="'+f.id+'">'+esc(f.name)+'</option>';}).join("")+'</optgroup>'; }).join(""); }
selH.innerHTML = opts(); selB.innerHTML = D.G.map(function(g){ return '<optgroup label="'+esc(g[1])+'">'+D.F.filter(function(f){return f.g===g[0] && f.role!=="見出しだけ" && f.role!=="見出し";}).map(function(f){return '<option value="'+f.id+'">'+esc(f.name)+'</option>';}).join("")+'</optgroup>'; }).join("");
function apply(scroll){
  main.setAttribute("style", vars(cur.h,cur.b));
  selH.value = cur.h; selB.value = cur.b;
  var H=byId[cur.h], B=byId[cur.b];
  document.getElementById("now").innerHTML = '見出し <b>'+esc(H.name)+'</b>（太さ '+H.hw+'）／本文 <b>'+esc(B.name)+'</b>（太さ '+B.bw+'）';
  document.querySelectorAll(".combo").forEach(function(c){ c.classList.toggle("cur", c.dataset.h===cur.h && c.dataset.b===cur.b); });
  if(scroll) document.getElementById("h-try").scrollIntoView({block:"start"});
}
selH.addEventListener("change", function(){ cur.h = selH.value; apply(false); });
selB.addEventListener("change", function(){ cur.b = selB.value; apply(false); });

document.getElementById("combos").innerHTML = D.C.map(function(c,i){
  return '<div class="combo" data-h="'+c[0]+'" data-b="'+c[1]+'"><div class="slides" style="'+vars(c[0],c[1])+'">'+slideHTML()+'</div><b>'+(i+1)+'. '+esc(c[2])+'</b><span>'+esc(c[3])+'</span><button type="button" id="cb'+i+'">上で大きく見る</button></div>';
}).join("");
document.getElementById("list").innerHTML = D.G.map(function(g){
  var fs = D.F.filter(function(f){return f.g===g[0];});
  return '<div class="grp-h"><h3>'+esc(g[1])+'（'+fs.length+'）</h3><span>'+esc(g[2])+'</span></div><div class="cards" style="margin-top:12px">'+fs.map(function(f){
    var st = "font-family:"+f.css+",sans-serif;";
    var canB = !(f.role==="見出しだけ"||f.role==="見出し");
    return '<div class="fc"><div class="fc-top"><b>'+esc(f.name)+'</b><span class="tag">'+esc(f.role)+'</span>'+(f.src==="mac"?'<span class="tag mac">このMacとiPhoneだけ</span>':'<span class="tag">Google Fonts</span>')+'</div>'+
      '<div class="sh" style="'+st+'font-weight:'+f.hw+'">'+esc(S.ch)+'</div>'+
      (canB?'<div class="sb" style="'+st+'font-weight:'+f.bw+'">'+esc(S.cb)+'</div>':'')+
      '<div class="sn" style="'+st+'font-weight:'+(canB?f.bw:f.hw)+'">'+esc(S.cl)+'</div>'+
      '<div class="note">'+esc(f.note)+'。太さ：'+(f.hw===f.bw?f.hw:f.bw+'・'+f.hw)+'</div>'+
      '<div class="acts"><button type="button" data-set="h" data-id="'+f.id+'">見出しに当てる</button>'+(canB?'<button type="button" data-set="b" data-id="'+f.id+'">本文に当てる</button>':'')+'</div></div>';
  }).join("")+'</div>';
}).join("");
document.addEventListener("click", function(e){
  var t = e.target.closest("button"); if(!t) return;
  if(t.dataset.set){ cur[t.dataset.set] = t.dataset.id; apply(true); return; }
  var c = t.closest(".combo"); if(c){ cur.h = c.dataset.h; cur.b = c.dataset.b; apply(true); }
});
apply(false);
})();
</script>
'''
out = HTML.replace("__URL__", url.replace("&", "&amp;")).replace("__DATA__", data).replace("字体を35こ並べました", "字体を%dこ並べました" % len(F)).replace("（32こ）", "（%dこ）" % sum(1 for f in F if f[8]=="g"))
open(sys.argv[1], "w", encoding="utf-8").write(out)
print("fonts", len(F), "google", sum(1 for f in F if f[8]=="g"), "chars", len(chars), "url", len(url))
