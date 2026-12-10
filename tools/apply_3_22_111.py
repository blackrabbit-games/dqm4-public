from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('Ver.3.22.110</title>','Ver.3.22.111</title>')
rep("const VERSION3280='3.22.110';","const VERSION3280='3.22.111';")
rep('<button type="button" data-rare-guide3310 onclick="openRareGuide3310()">レアモンスター出現場所</button>','<button type="button" data-rare-guide3310 onclick="openRareGuide3310()">レアモンスター出現場所</button><button type="button" data-best-build3311 onclick="openBestBuild3311()">最強モンスター育成</button>')
rep('<h2>レベル上げ・メタル狩り</h2><button type="button" onclick="openMetalPlan3304()">専用配合リスト・育成手順 ›</button>','<h2>レベル上げ・メタル狩り</h2>'+ "'+metalRingHTML3311()+'"+'<button type="button" onclick="openMetalPlan3304()">専用配合リスト・育成手順 ›</button><h3>通常メタル狩り（再使用待ち）</h3>')
rep('<details><summary>有料DLC：メタル変化リング</summary><p>マルタクリア後に解放。効果約3分（戦闘中停止）、再使用30分後。地方移動・ルーラで解除。魔界到達後の推奨：パインパレス・入口で使用、生命樹の根でMP回復。</p></details>','')
rep('if(m&&!m.open)m.showModal();body.scrollTop=0;return true;\n}\n\nfunction openScoutGuide3308(){','if(m&&!m.open)m.showModal();body.scrollTop=0;ringTimerPaint3311();return true;\n}\n\nfunction openScoutGuide3308(){')
rep('\nload20();\nwindow.PlannerTest=',r"""

/* Ring cooldown is a manual real-time estimate, not game telemetry. */
const ringKey3311='dqm4-ring-timer-3311';
let ringTimer3311={left:1800000,since:0},ringTick3311=null;
try{const q=JSON.parse(localStorage.getItem(ringKey3311)||'null');if(q&&Number.isFinite(q.left)&&q.left>=0&&q.left<=1800000&&Number.isFinite(q.since)&&q.since>=0)ringTimer3311=q;}catch(e){}
function ringLeft3311(now=Date.now()){return Math.max(0,ringTimer3311.left-(ringTimer3311.since?Math.max(0,now-ringTimer3311.since):0));}
function ringSave3311(){try{localStorage.setItem(ringKey3311,JSON.stringify(ringTimer3311));}catch(e){}}
function ringAction3311(action){
 const now=Date.now();
 if(action==='start')ringTimer3311={left:1800000,since:now};
 else if(action==='pause')ringTimer3311={left:ringLeft3311(now),since:0};
 else if(action==='resume'&&ringLeft3311(now)>0&&!ringTimer3311.since)ringTimer3311.since=now;
 else if(action==='reset')ringTimer3311={left:1800000,since:0};
 ringSave3311();ringTimerPaint3311();
}
function ringTimerPaint3311(){
 const el=document.getElementById('ringTime3311');
 if(!el){if(ringTick3311!==null){clearInterval(ringTick3311);ringTick3311=null;}return;}
 const ms=ringLeft3311(),n=Math.ceil(ms/1000);
 el.textContent=String(Math.floor(n/60)).padStart(2,'0')+':'+String(n%60).padStart(2,'0');
 document.getElementById('ringStatus3311').textContent=ms===0?'再使用目安：到達':ringTimer3311.since?'計測中':'停止中';
 if(ms===0&&ringTimer3311.since){ringTimer3311={left:0,since:0};ringSave3311();}
 if(ringTimer3311.since&&ringTick3311===null)ringTick3311=setInterval(ringTimerPaint3311,500);
 if(!ringTimer3311.since&&ringTick3311!==null){clearInterval(ringTick3311);ringTick3311=null;}
}
function metalRingHTML3311(){
 const checks=['狩り役と育成枠を編成','経験値アップ付き装備（1体）','元気玉／超元気玉','生命樹の根で回復・買い物完了'];
 const route=(region,place)=>'<section class="panel"><b>'+region+'／'+place+'</b><small>周回模式図（地形・座標なし）</small><div class="ringRoute3311"><span>生命樹の根</span><span>↓</span><span>付近でリング使用</span><span>↓</span><span>メタル系と連戦</span><span>↓</span><span>根でMP回復・徒歩で再周回</span></div></section>';
 return '<article class="panel ringGuide3311"><h3>メタル変化リング（購入済み）</h3><p>マルタクリア後、道具から使用。約3分（戦闘中停止）。再使用はプレイ時間30分。</p><small>ルーラ・マップ移動で解除。効果終了後も残ったメタルは倒せる。</small><h4>進行別出現</h4><p>マルタクリア：メタルスライム<br>タイボク到達：メタルハンター<br>タイジュ到達：はぐれメタル<br>魔界到達：メタルキング</p><small>メタルハンターの解放時期は攻略資料間に差あり。出現はゲーム内で確認。</small><h4>おすすめ狩り場</h4>'+route('マルタ','沈没船')+route('タイジュ','パインパレス・入口')+route('タイジュ','豊作の神殿・入口')+'<h4>準備</h4>'+checks.map(t=>'<label class="ringCheck3311"><input type="checkbox"> '+esc(t)+'</label>').join('')+'<p>経験値アップ小／中／大：1.1／1.3／1.5倍。元気玉：10戦1.5倍、超元気玉：25戦2倍。装備は重複不要。</p><button type="button" onclick="openMetalPlan3304()">専用育成手順 ›</button><h4>再使用タイマー</h4><strong id="ringTime3311" class="ringTime3311">30:00</strong><small id="ringStatus3311">停止中</small><div class="ringButtons3311"><button type="button" onclick="ringAction3311(\'start\')">使用・開始</button><button type="button" onclick="ringAction3311(\'pause\')">一時停止</button><button type="button" onclick="ringAction3311(\'resume\')">再開</button><button type="button" onclick="ringAction3311(\'reset\')">リセット</button></div><small>手動の実時間計測。ゲームを中断したら停止。ゲーム内の残り時間を優先。</small><details><summary>出典</summary><small>Game8 839523・839023・850062／アルテマ metalhenkaring・metalking／ゲームコンダクター level-up（2026-12-10）。地形・最速周回の実測なし。</small></details></article>';
}

const bestBuilds3311=[
 {name:'メタルハンター',phase:'序盤',role:'物理',size:'S',parents:['トルトリーナ','さまようよろい'],steps:['コドラ × どろにんぎょう → メタッピー。','フェアリードラゴン × メタッピー → トルトリーナ。','くみひもこぞう × ズッキーニャ → たけやりへい。','がいこつ × たけやりへい → さまようよろい。'],skills:['剣術85SP：さみだれ斬り','攻撃力アップ系','すばやさアップ系'],use:'通常戦・メタル狩り。Lv20でメタルハンター。'},
 {name:'コアトル',phase:'中盤',role:'範囲攻撃',size:'L',parents:['ウィングスネーク','サイレス'],steps:['爆発の心を持つ個体を用意。最大SPまで振り配合し、爆発の極意に進化。','最終親に爆発の極意を継承してからコアトルを作る。'],skills:['爆発の極意：ビッグバン','MPアップ系','耐性ガード系'],use:'爆発のコツ＋爆発ブレイク大（Lv40）、Lの複数回行動。'},
 {name:'スライムベホマズン',phase:'中盤',role:'回復',size:'S',parents:['ベホマスライム','キングスライム'],steps:['ホイミスライムのHP回復120SPと全体回復120SPを用意。','配合で超回復SPを作り、最終親に継承。完成までは固有の全体回復を使用。'],skills:['全体回復30SP：ベホマラー／120SP：ベホマズン','超回復SP200SP（進化後）','かしこさアップ・MPアップ系'],use:'全体回復・蘇生。回復優先。'},
 {name:'メタルキング',phase:'中盤',role:'盾',size:'S',parents:['はぐれメタル','はぐれメタル'],steps:['メタルスライム2体ずつを配合し、はぐれメタル2体を作る。','バブルスライム等のHPアップ1を育て、最終親に継承。'],skills:['王道50SP：みがわり','HPアップ4','守護神75SP：めいそう（または守備力アップ系）'],use:'みがわりで味方を保護。'},
 {name:'キラーマシン2',phase:'終盤',role:'物理',size:'S',parents:['キラーマシン','ヘルクラッシャー'],steps:['キラーマシンの固有スキル「剣闘士」を残す。','しびれくらげ等から攻撃力アップ系、アクアスライム等からすばやさアップ系を継承。'],skills:['剣闘士：居合一閃（対戦）／けんごうSP（攻略）','攻撃力アップ4','すばやさアップ4'],use:'物理火力・対戦。'},
 {name:'ダークドレアム',phase:'最終',role:'物理',size:'L',four:['デスタムーア','竜神王','邪竜軍王ガリンガ','デスピサロ'],steps:['デスタムーア：キラーマジンガ × ムドー。','竜神王：竜王 × 暗黒神ラプソーン。','邪竜軍王ガリンガ：魔戦士ルギウス × ハデスナイト。','デスピサロ：エビルプリースト・ギガデーモン・アンドレアル・ヘルバトラーの4体配合。','祖父母4体を2組に分け、できた親同士を配合。剣闘士と攻撃力アップ系を親に準備。'],skills:['剣闘士：居合一閃','攻撃力アップ4','すばやさアップ4（耐性型はガードSP）'],use:'Lv60のL特性「心眼」。対戦では居合一閃を主軸。'},
 {name:'ゾーマ',phase:'最終',role:'呪文',size:'L',four:['邪神ニズゼルファ','シドー','キングヒドラ','バラモスゾンビ'],steps:['祖父母4体を2組に分け、できた親同士を配合。','ホイミスライム等からかしこさアップ1を2系統用意。アップ4・3を別々に完成させ親に継承。'],skills:['固有スキル：ゾーマ（マヒャデドス）','かしこさアップ4','かしこさアップ3（耐性型はガードSP）'],use:'氷結・闇の呪文攻撃。性格れいせい。'},
 {name:'ラーミア',phase:'最終',role:'回復',size:'L',parents:['しんりゅう','聖鳥テペル'],steps:['ホイミスライム等のHP回復120SP＋スライムベホマズン等の全体回復120SPを配合。','超回復SPを最終親へ継承。かしこさアップ系・耐性スキルも準備してラーミアを作る。'],skills:['超回復SP50SP：ベホマラー／150SP：ザオリク／200SP：ベホマズン','かしこさアップ4','ウルトラガードSP（またはすばやさアップ4）'],use:'回復・蘇生。ウルトラガードSPはタマゴ・他国マスター報酬の証。'}
];
let bestRole3311='all';
function bestPaint3311(){
 const host=document.getElementById('bestRows3311');if(!host)return;
 const names=Object.fromEntries(Object.entries(M).map(([id,m])=>[m.n,id]));
 host.innerHTML=bestBuilds3311.filter(g=>bestRole3311==='all'||g.role===bestRole3311).map(g=>'<article class="panel bestCard3311"><div class="row">'+(names[g.name]?art(names[g.name]):'')+'<div class="grow"><b>'+esc(g.name)+'</b><small>'+esc(g.phase+'／'+g.role+'／'+g.size)+'</small></div></div><b>'+esc((g.parents||g.four).join(' × '))+'</b>'+(g.four?'<small>祖父母4体配合／Dクラス優勝後</small>':'')+'<details><summary>配合・スキル継承手順</summary><ol>'+g.steps.map(t=>'<li>'+esc(t)+'</li>').join('')+'</ol><h4>完成スキル</h4><ul>'+g.skills.map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul><small>'+esc(g.use)+'</small></details></article>').join('');
}
function openBestBuild3311(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 bestRole3311='all';
 body.innerHTML='<section class="metalGuide3304 bestGuide3311"><button type="button" onclick="openMenu20()">‹ その他</button><h2>最強モンスター育成</h2><select aria-label="役割" onchange="bestRole3311=this.value;bestPaint3311()"><option value="all">全用途</option>'+[...new Set(bestBuilds3311.map(g=>g.role))].map(r=>'<option>'+esc(r)+'</option>').join('')+'</select><small>親Lv10以上。継承は最終配合前に準備。配合画面で子・スキル候補を確認。</small><div id="bestRows3311"></div><details><summary>共通スキルの作り方</summary><p>能力アップ1→2→3→4：下位を最大まで振って配合。アップ3を残す場合は別系統で育成。</p><p>超回復SP：HP回復120SP＋全体回復120SP。爆風ガードSP：風ガード＋爆発ガードを最大まで振って配合。</p><small>最終継承親・実戦火力は未検証。</small></details><details><summary>参考資料</summary><small>Game8 841441・850363・850364・850535・850360・850933／GameWith 590867・591712・592142／hyperWiki mn184。2026-12-10確認。用途別の推奨例。</small></details></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;bestPaint3311();return true;
}
load20();
window.PlannerTest=""")
s=s.replace('</style>','.ringGuide3311 .ringRoute3311{display:grid;gap:3px;text-align:center}.ringRoute3311 span{padding:3px;overflow-wrap:anywhere}.ringRoute3311 span:nth-child(odd){border:1px solid var(--line);border-radius:6px}.ringCheck3311{display:block;padding:4px 0}.ringTime3311{font-size:26px;font-variant-numeric:tabular-nums}.ringButtons3311{display:flex;flex-wrap:wrap;gap:5px}.bestGuide3311 #bestRows3311{display:grid;gap:8px;min-width:0}.bestCard3311 .grow{min-width:0;overflow-wrap:anywhere}.bestCard3311 details{padding-top:6px}.bestCard3311 li{margin:4px 0;overflow-wrap:anywhere}</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.111 best builds; syntax OK')
