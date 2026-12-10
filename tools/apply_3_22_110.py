from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('Ver.3.22.109</title>','Ver.3.22.110</title>')
rep("const VERSION3280='3.22.109';","const VERSION3280='3.22.110';")
rep('<button type="button" data-one-more3309 onclick="openOneMore3309()">あと1体で配合</button>','<button type="button" data-one-more3309 onclick="openOneMore3309()">あと1体で配合</button><button type="button" data-rare-guide3310 onclick="openRareGuide3310()">レアモンスター出現場所</button>')
rep('\nload20();\nwindow.PlannerTest=',r"""
/* 15 rare species, area-level schematic, no unverified coordinates. */
const rareAreas3310=[
 {region:'カレキ地方',areas:[['カレキ平原','草むら',['スライムタワー','ピッキー','メソコボルト']],['ジメジメ湿原','草むら',['スライムタワー','ピッキー','メソコボルト']]]},
 {region:'マルタ地方',areas:[['トコナッツ海岸','タル',['スマイルリザード','シャドー']],['うずしお海底','タル',['ギャオース','スマイルリザード','シャドー']]]},
 {region:'タイボク地方',areas:[['ヒガンノ竹林','タケノコ',['スラッピー','ミステリドール','きめんどうし']],['シデン棚田','地蔵',['スラッピー','ミステリドール','きめんどうし']],['からくり庭園','地蔵',['スラッピー','ミステリドール','きめんどうし']]]},
 {region:'ジュヒョウ地方',areas:[['ガチゴチ氷河','氷塊',['ばくだんいわ','よろいのきし','ポムポムボム']],['ゴウセツ岳','雪だるま',['ばくだんいわ','よろいのきし','ポムポムボム']]]},
 {region:'タイジュ地方',areas:[['リョクオー平野','かぼちゃ',['ボスガルム','サイレス','サターンヘルム']],['もぎもぎ台地','リンゴ',['ボスガルム','サイレス','サターンヘルム']],['ネクタリア湖','スイカ',['ボスガルム','サイレス','サターンヘルム']]]}
];
let rareRegion3310='all',rareQuery3310='',rareOwned3310='all';
function rareRows3310(){
 const names=new Map(Object.entries(M).map(([id,m])=>[m.n,id]));
 const q=normalize30(rareQuery3310);
 return rareAreas3310.filter(r=>rareRegion3310==='all'||r.region===rareRegion3310).map(r=>({...r,areas:r.areas.map(([area,obj,ns])=>({area,obj,monsters:ns.map(n=>({n,id:names.get(n)})).filter(x=>(!q||normalize30([x.n,area,obj,r.region].join(' ')).includes(q))&&(rareOwned3310==='all'||!get(state.stock,x.id)))})).filter(a=>a.monsters.length)})).filter(r=>r.areas.length);
}
function rarePaint3310(){
 const h=document.getElementById('rareRows3310');if(!h)return;
 const rows=rareRows3310(),total=new Set(rows.flatMap(r=>r.areas.flatMap(a=>a.monsters.map(x=>x.n)))).size;
 h.innerHTML='<small>'+total+'種／'+rows.reduce((n,r)=>n+r.areas.length,0)+'エリア</small>'+rows.map(r=>'<article class="panel rareRegion3310"><h3>'+esc(r.region)+'</h3><div class="rareSchematic3310"><small>エリア模式図（位置・距離は未確認）</small>'+r.areas.map(a=>'<section class="rareArea3310"><div class="rareAreaHead3310"><b>'+esc(a.area)+'</b><span>'+esc(a.obj)+'</span></div>'+a.monsters.map(x=>'<div class="row rareMonster3310">'+(x.id?art(x.id):'')+'<div class="grow"><b>'+esc(x.n)+'</b><small>'+esc(M[x.id]?.r||'')+'／昼夜</small></div><small>所持 '+get(state.stock,x.id)+'体</small></div>').join('')+'</section>').join('')+'</div></article>').join('')+(rows.length?'':'<p>該当なし</p>');
}
function openRareGuide3310(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 rareRegion3310='all';rareQuery3310='';rareOwned3310='all';
 body.innerHTML='<section class="metalGuide3304 rareGuide3310"><button type="button" onclick="openMenu20()">‹ その他</button><h2>レアモンスター出現場所</h2><div class="panel"><p>カレキ城のイベントで聖鳥のじょうろ入手。揺れる目印に水をかける → 抽選 → スカウト。別エリアへルーラで復活。</p><small>からくり屋敷の掛け軸は対象外。</small></div><input type="search" aria-label="レアモンスター検索" placeholder="名前・エリア・目印" oninput="rareQuery3310=this.value;rarePaint3310()"><select aria-label="地方" onchange="rareRegion3310=this.value;rarePaint3310()"><option value="all">全地方</option>'+rareAreas3310.map(r=>'<option>'+esc(r.region)+'</option>').join('')+'</select><select aria-label="所持条件" onchange="rareOwned3310=this.value;rarePaint3310()"><option value="all">すべて</option><option value="missing">未所持のみ</option></select><div id="rareRows3310"></div><details><summary>出典・確認範囲</summary><small>GameWith 575828・591527・590758／Game8 841196・850326・850338・850778・850925。図鑑の一部旧出現条件とは異なる（ジメジメ湿原、うずしお海底）。2026年12月10日照合。地形画像・正確なオブジェクト座標未確認。出現率は掲載しない。</small></details></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;rarePaint3310();return true;
}
load20();
window.PlannerTest=""")
s=s.replace('</style>','.rareGuide3310 #rareRows3310,.rareSchematic3310{display:grid;gap:8px;min-width:0}.rareArea3310{border:1px solid var(--line);border-radius:8px;padding:8px;min-width:0}.rareAreaHead3310{display:flex;justify-content:space-between;gap:6px;flex-wrap:wrap}.rareAreaHead3310 span{font-size:12px;font-weight:bold}.rareMonster3310{padding:5px 0;border-top:1px solid var(--line)}.rareGuide3310 .grow{min-width:0;overflow-wrap:anywhere}</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.110 rare guide; syntax OK')
