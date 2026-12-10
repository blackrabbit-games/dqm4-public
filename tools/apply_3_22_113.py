from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('Ver.3.22.112</title>','Ver.3.22.113</title>')
rep("const VERSION3280='3.22.112';","const VERSION3280='3.22.113';")
rep('<button type="button" data-skill-lookup3312 onclick="openSkillLookup3312()">スキル逆引き・継承</button>','<button type="button" data-skill-lookup3312 onclick="openSkillLookup3312()">スキル逆引き・継承</button><button type="button" data-boss-guide3313 onclick="openBossGuide3313()">ボス攻略・おすすめ編成</button>')
rep('\nload20();\nwindow.PlannerTest=',r"""
// Boss guide: read-only. Enemy weaknesses are not playable species resistances.
const bossGroups3313=[
 ['カレキ','荒れ地の洞くつ','コガラッサ','なし','攻撃役と回復役を含む4体を用意。'],
 ['カレキ','沈黙のほこら B1','ドン・グオーン','氷結','怒り中は防御。氷結攻撃と回復。幻惑も有効。'],
 ['マルタ','沈没船','海賊バロウ','なし','取り巻きに火攻撃。ボスは幻惑も有効。'],
 ['タイボク','からくり屋敷','暗黒武将カツナリ','火','火属性の攻撃とスクルト。'],
 ['ジュヒョウ','わざわいの塔','ギガテス','電撃・幻惑','電撃攻撃。幻惑で物理を抑える。'],
 ['ジュヒョウ','わざわいの塔','ゾルバルド','氷結・弱体化','氷結攻撃とルカニ。'],
 ['タイジュ','パインパレス','バエネーの子分','なし','息攻撃にぎゃくふう。'],
 ['タイジュ','パインパレス','バエネー','火・風','取り巻きから処理。眠り対策。'],
 ['タイジュ','豊作の神殿','グルゴーマ','光・弱体化','20ターン以内に撃破必須。光攻撃・眠り・マヒ対策。'],
 ['タイジュ','豊作の神殿','凶座長グルゴーマ','光・電撃','連戦。混乱対策とぎゃくふう。'],
 ['魔界','沈黙のほこら 最深部','デモン・グオーン（共闘）','氷結','狙われた個体は防御。幻惑を活用。'],
 ['魔界','愁嘆の魔巣 1F','守護信徒リューロ','水','水属性・マヒ対策。ぎゃくふう。'],
 ['魔界','愁嘆の魔巣 4F','守護信徒ムーチス','地・光','地・光攻撃。呪文封じ対策。'],
 ['魔界','愁嘆の魔巣 7F','守護信徒トノイト','氷結','マホカンタに注意。物理・息を優先。'],
 ['魔界','愁嘆の魔巣 9F','守護信徒グルーシ','電撃','即死対策・蘇生役を準備。電撃攻撃。'],
 ['魔界','愁嘆の魔巣 13F','守護信徒ルドラ','火・幻惑','火属性攻撃。守備低下はスクルトで対処。'],
 ['魔界','愁嘆の魔巣 頂上','邪黒鳥テペル','光','光攻撃と全体回復。'],
 ['魔界','愁嘆の魔巣 頂上','真邪黒鳥テペル','水・電撃・光','みがわりに依存しない。全体回復と息反射。'],
 ['クリア後','愁嘆の魔巣 1F','ジャミ','なし','呪文反射に注意。眠り対策。','超回復の証／衝撃ガードの証'],
 ['クリア後','愁嘆の魔巣 4F','ゴンズ','氷結','氷結攻撃と守備強化。','けんごうの証／爆風ガードの証'],
 ['クリア後','愁嘆の魔巣 7F','ゲマ','電撃・幻惑','電撃攻撃。火・氷結耐性。','闇の爆炎の証／流氷ガードの証'],
 ['クリア後','愁嘆の魔巣 9F','イブール','水・地','水・地攻撃と全体回復。','聖なる吹雪の証／白黒ガードの証'],
 ['クリア後','愁嘆の魔巣 13F','ミルドラース','水','水攻撃。全体回復を維持。','グランドブレスの証／溶岩ガードの証'],
 ['クリア後','愁嘆の魔巣 頂上','エスターク','爆発','爆発攻撃。後半の回復を優先。','グランスペルの証／稲妻ガードの証']
];
const bossParties3313=[
 {name:'序盤（カレキ・マルタ）',regions:['カレキ','マルタ'],members:[['ドラゴン','息攻撃'],['ランドセーラー','攻撃'],['ホイミスライム','回復'],['はなカワセミ','補助']]},
 {name:'中盤（タイボク・ジュヒョウ）',regions:['タイボク','ジュヒョウ'],members:[['はぐれメタル','盾'],['ドラゴン','息攻撃'],['メタルハンター','物理'],['ヘルコンドル','全体回復']]},
 {name:'終盤（タイジュ・魔界）',regions:['タイジュ','魔界'],members:[['シャンタク','光・風／ぎゃくふう'],['ホークブリザード','氷結攻撃'],['スライムフェアリー','全体回復'],['メタルキング','耐久']]},
 {name:'クリア後',regions:['クリア後'],members:[['キラーマシン2','物理'],['ケイローン','攻撃'],['スライムベホマズン','超回復SP'],['ゴッドライダー','回復・補助']]}
];
let bossQuery3313='',bossRegion3313='all';
function bossPartyHTML3313(g){
 const names=new Map(Object.entries(M).map(([id,m])=>[m.n,id]));
 return '<article class="panel"><h3>'+esc(g.name)+'</h3>'+g.members.map(([name,role])=>{
  const id=names.get(name),m=M[id];return '<div class="row bossMember3313">'+(id?art(id):'')+'<div class="grow"><b>'+esc(name)+'</b><small>'+esc(role)+(id?'／所持 '+get(state.stock,id)+'体':'／図鑑未照合')+'</small>'+(m&&allLoc(m).length?'<small>'+esc(allLoc(m).join(' ／ '))+'</small>':'')+'</div></div>';
 }).join('')+'<small>全員Sサイズの編成例。所持数は育成・サイズ・スキルの完成を保証しません。</small></article>';
}
function bossPaint3313(){
 const host=document.getElementById('bossRows3313');if(!host)return;
 const q=normalize30(bossQuery3313);
 const rows=bossGroups3313.filter(r=>(bossRegion3313==='all'||r[0]===bossRegion3313)&&(!q||normalize30(r.join(' ')).includes(q)));
 const regions=[...new Set(rows.map(r=>r[0]))];
 host.innerHTML='<small>'+rows.length+'戦</small>'+regions.map(region=>{
 const list=rows.filter(r=>r[0]===region),inner=list.map(r=>'<article class="panel bossCard3313"><h3>'+esc(r[2])+'</h3><small>'+esc(r[1])+'</small><b>弱点・有効異常：'+esc(r[3])+'</b><p>'+esc(r[4])+'</p>'+(r[5]?'<small>ドロップ候補：'+esc(r[5])+'</small>':'')+'</article>').join('');
 return region==='魔界'||region==='クリア後'?'<details '+(bossRegion3313===region||q?'open':'')+'><summary>'+esc(region)+'（ネタバレ） '+list.length+'戦</summary>'+inner+'</details>':'<h3>'+esc(region)+'</h3>'+inner;
 }).join('')+(!rows.length?'<p>該当なし</p>':'')+'<h3>おすすめ編成</h3>'+bossParties3313.filter(g=>bossRegion3313==='all'||g.regions.includes(bossRegion3313)).map(bossPartyHTML3313).join('')+'<article class="panel"><h3>準備</h3><p>弱点攻撃・全体回復・蘇生・状態異常対策。クリア後の6体は別マップへ移動して戻ると再戦可能。証は確率ドロップ。</p><button type="button" onclick="openSkillLookup3312()">スキル逆引き ›</button><button type="button" onclick="openMetalGuide3304()">レベル上げ ›</button></article>';
}
function openBossGuide3313(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 bossQuery3313='';bossRegion3313='all';
 body.innerHTML='<section class="metalGuide3304 bossGuide3313"><button type="button" onclick="openMenu20()">‹ その他</button><h2>ボス攻略・おすすめ編成</h2><input type="search" aria-label="ボス検索" placeholder="ボス・弱点・証" oninput="bossQuery3313=this.value;bossPaint3313()"><select aria-label="地方" onchange="bossRegion3313=this.value;bossPaint3313()"><option value="all">全地方</option>'+[...new Set(bossGroups3313.map(r=>r[0]))].map(r=>'<option>'+esc(r)+'</option>').join('')+'</select><div id="bossRows3313"></div><details><summary>出典</summary><small>ゲーム攻略サイトの掲載情報を整理（2026-12-10）。編成例の実戦・最短配合は未検証。敵の弱点と仲間の耐性は別。</small><p><a href="https://game-cap.com/dqm4/bosses.html" target="_blank" rel="noopener noreferrer">game-cap ボス攻略</a> ／ <a href="https://game-cap.com/dqm4/story-party.html" target="_blank" rel="noopener noreferrer">編成</a> ／ <a href="https://gameconductor.com/dqm4/story/hidden-boss/" target="_blank" rel="noopener noreferrer">裏ボス</a> ／ <a href="https://gamewith.jp/monsters4/591734" target="_blank" rel="noopener noreferrer">裏ボス報酬（GameWith）</a></p></details></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;bossPaint3313();return true;
}
load20();
window.PlannerTest=""")
s=s.replace('</style>','.bossGuide3313 #bossRows3313{display:grid;gap:8px;min-width:0}.bossGuide3313 details .panel{margin-top:8px}.bossCard3313 p{margin:4px 0}.bossCard3313 b,.bossMember3313 small{display:block;overflow-wrap:anywhere}.bossMember3313 .grow{min-width:0;overflow-wrap:anywhere}.bossMember3313{border-top:1px solid var(--line);padding:6px 0}.bossGuide3313 input,.bossGuide3313 select{width:100%;min-width:0;max-width:100%}</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.113 boss guide; syntax OK')
