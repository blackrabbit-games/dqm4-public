from pathlib import Path
import re, tempfile, subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
rep("Ver.3.22.104</title>","Ver.3.22.105</title>")
rep("const VERSION3280='3.22.104';","const VERSION3280='3.22.105';")
rep("function openMetalGuide3304(){",r"""const metalMaps3305={
 'メタルスライム':{region:'タイボク地方',map:'https://game-cap.com/dqm4/spawn-map/taiboku.html',detail:'https://game8.jp/dqm4/850944',points:['シデン棚田','ヒガンノ竹林','からくり庭園'],extra:[['カレキ地方','ぬかるむ窪地','北の水たまりが点在する湿地'],['カレキ地方','水浴びの池','北へ進み、川の手前の木と白い花'],['マルタ地方','マルタ地方・旅の扉','南西の海沿い、赤い花のそばの岩'],['ジュヒョウ地方','ジュヒョウ地方・旅の扉','北東の氷上'],['タイジュ地方','大きな菜園','カボチャの横を通り、キャベツ手前の草地']]},
 'はぐれメタル':{region:'ジュヒョウ地方',map:'https://game-cap.com/dqm4/spawn-map/jyuhyou.html?m=hagure_metal',detail:'https://game8.jp/dqm4/850936',points:['シバレル雪原','ゴウセツ岳'],extra:[['ジュヒョウ地方','ガチゴチ氷河','地点によって5%・30%の出現報告。地図で確認'],['タイジュ地方','もぎもぎ台地','出現マップで確認'],['タイジュ地方','ネクタリア湖','出現マップで確認']]},
 'メタルキング':{region:'タイジュ地方',map:'https://game-cap.com/dqm4/spawn-map/taijyu.html?m=metarukingu',detail:'https://game8.jp/dqm4/850933',points:['リョクオー平野','もぎもぎ台地','ネクタリア湖'],extra:[]}
};
function metalMapLink3305(url,label){
 return '<a class="metalMapLink3305" href="'+esc(url)+'" target="_blank" rel="noopener noreferrer">'+esc(label)+' ↗</a>';
}
/* Use external interactive maps without copying image files to the public repository. */
function metalMapPreview3305(g,m){
 const key=g.name==='メタルスライム'?'slime':g.name==='はぐれメタル'?'hagure':'king';
 return '<details class="metalMapPreview3305" data-metal-map="'+key+'"><summary>地図を画面内で表示・拡大</summary><div class="metalFrameWrap3305"><iframe title="'+esc(g.name)+'の出現マップ" loading="lazy" data-metal-map-url="'+esc(m.map)+'" referrerpolicy="no-referrer"></iframe></div><small>地図提供元が埋め込みを許可していない場合は表示できません。その場合は下のリンクから開いてください。</small>'+metalMapLink3305(m.map,'地図を別画面で拡大')+'</details>';
}
document.addEventListener('toggle',e=>{
 const d=e.target;if(!d.matches?.('.metalMapPreview3305[open]'))return;
 const frame=d.querySelector('iframe[data-metal-map-url]');
 if(frame&&!frame.getAttribute('src'))frame.src=frame.dataset.metalMapUrl;
},true);
function metalMapHTML3305(g){
 const m=metalMaps3305[g.name];if(!m)return '';
 return '<section class="metalMaps3305"><h4>出現マップ：'+esc(m.region)+'</h4><div class="metalMapLinks3305">'+metalMapLink3305(m.map,'地図で出現位置を確認')+metalMapLink3305(m.detail,'地点別の地図・現地画像')+'</div>'+metalMapPreview3305(g,m)+'<small>外部攻略サイトの実際のフィールド地図。地図上で「'+esc(g.name)+'」を選択すると絞り込みできます。</small><h4>ルーラから出現地点まで</h4><small>下図は移動手順の模式図です。地形・距離・座標は表していません。</small><div class="metalRoute3305">'+g.steps.map(([a,b],i)=>'<div class="metalSpot3305"><span class="metalNumber3305">'+(i+1)+'</span><div class="grow"><small>ルーラ先</small><b>'+esc(a)+'</b><div class="metalWalk3305"><span aria-hidden="true">↓</span> '+esc(b)+'</div><div class="metalPin3305">● '+esc(m.points[i]||'出現地点')+'</div></div></div>').join('<div class="metalNext3305">↓ 次の地点へルーラ</div>')+'<div class="metalNext3305">↻ '+esc(g.reset)+'</div></div>'+(m.extra.length?'<details><summary>ほかの出現場所</summary>'+m.extra.map(([r,a,b])=>'<div class="metalExtra3305"><small>'+esc(r)+'</small><b>'+esc(a)+'</b><small>'+esc(b)+'</small></div>').join('')+metalMapLink3305('https://game-cap.com/dqm4/spawn-map.html','全地方の出現マップ')+'</details>':'')+'</section>';
}
function openMetalGuide3304(){""")
rep("<small>'+esc(g.areas)+'</small><h4>おすすめ周回</h4><ol>'+g.steps.map(([a,b])=>'<li><b>'+esc(a)+'</b><small>'+esc(b)+'</small></li>').join('')+'</ol><div class=\"metalReset3304\">'+esc(g.reset)+'</div></article>", "<small>'+esc(g.areas)+'</small>'+metalMapHTML3305(g)+'</article>")
css=r"""
.metalMapPreview3305{margin:8px 0;min-width:0}.metalMapPreview3305 summary{cursor:pointer;font-weight:700}.metalFrameWrap3305{width:100%;height:420px;max-height:70vh;margin:8px 0;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:white}.metalFrameWrap3305 iframe{width:100%;height:100%;border:0;display:block}.metalMaps3305{margin-top:12px;min-width:0}
.metalMapLinks3305{display:grid;gap:6px;margin:8px 0}
.metalMapLink3305{display:block;padding:10px 8px;border:1px solid #5189af;border-radius:8px;text-align:center;font-weight:700;overflow-wrap:anywhere;text-decoration:none}
.metalRoute3305{display:grid;gap:4px;margin:8px 0}
.metalSpot3305{display:flex;gap:8px;align-items:flex-start;padding:10px;border:1px solid var(--line);border-radius:8px;min-width:0}
.metalSpot3305 .grow{min-width:0;overflow-wrap:anywhere}
.metalNumber3305{display:grid;place-items:center;border-radius:50%;width:24px;height:24px;background:#245676;color:white;flex-shrink:0}
.metalWalk3305{padding:6px 0;color:inherit;font-size:13px}
.metalPin3305{font-weight:700;color:#90e1c1}
.metalNext3305{text-align:center;font-size:12px;padding:4px 0;overflow-wrap:anywhere}
.metalExtra3305{border-top:1px solid var(--line);padding:7px 0}
"""
s=s.replace('</style>',css+'</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.105 metal map references and route diagrams; syntax OK')
