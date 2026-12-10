from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep("Ver.3.22.106</title>","Ver.3.22.107</title>")
rep("const VERSION3280='3.22.106';","const VERSION3280='3.22.107';")
a=s.index('const metalMaps3305=')
b=s.index('function metalMapLink3305(',a)
maps=s[a:b]
maps,n=re.subn(r",map:'https://[^']+',detail:'https://[^']+'","",maps)
assert n==3
maps=maps.replace('地図で確認','詳細位置は未確認').replace('出現マップで確認','詳細位置は未確認')
c=s.index('function openMetalGuide3304(){',b)
s=s[:a]+maps+r"""
/* Local route diagrams. No iframe, remote map links, fetch, or external map assets. */
function metalMapZoom3306(el){
 const box=el.closest('.metalLocal3306')?.querySelector('.metalDiagram3306');
 if(box&&['100','150','200'].includes(el.value))box.style.width=el.value+'%';
}
function metalMapHTML3305(g){
 const m=metalMaps3305[g.name];if(!m)return '';
 return '<section class="metalMaps3305"><h4>出現地点・周回案内：'+esc(m.region)+'</h4><small>模式図（実地形・座標未確認）</small><section class="metalLocal3306"><label>表示倍率 <select aria-label="地図の表示倍率" onchange="metalMapZoom3306(this)"><option value="100">100%</option><option value="150">150%</option><option value="200">200%</option></select></label><div class="metalViewport3306"><div class="metalDiagram3306">'+g.steps.map(([a,b],i)=>'<article class="metalLocation3306"><div class="metalLocationHead3306"><span class="metalNumber3305">'+(i+1)+'</span><b>'+esc(m.points[i]||'出現地点')+'</b></div><div class="metalWarp3306"><span aria-hidden="true">◆</span><div><small>ルーラ地点</small><b>'+esc(a)+'</b></div></div><div class="metalPath3306"><span aria-hidden="true">↓</span><small>'+esc(b)+'</small></div><div class="metalTarget3306"><svg width="20" height="25" viewBox="0 0 20 25" aria-hidden="true"><path d="M10 24S1 13 1 9a9 9 0 1 1 18 0c0 4-9 15-9 15Z" fill="#d95656"/><circle cx="10" cy="9" r="3" fill="#fff"/></svg><div><small>出現エリア</small><b>'+esc(m.points[i]||'出現地点')+'</b></div></div></article>').join('<div class="metalNext3305">↓ 次の地点へルーラ</div>')+'<div class="metalNext3305">↻ '+esc(g.reset)+'</div></div></div></section>'+(m.extra.length?'<details><summary>ほかの出現場所</summary>'+m.extra.map(([r,a,b])=>'<div class="metalExtra3305"><small>'+esc(r)+'</small><b>'+esc(a)+'</b><small>'+esc(b)+'</small></div>').join('')+'</details>':'')+'</section>';
}
"""+s[c:]
css=r"""
.metalLocal3306{min-width:0;margin:8px 0}
.metalLocal3306 label{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:13px;margin-bottom:8px}
.metalLocal3306 select{font-size:16px;min-width:90px}
.metalViewport3306{max-width:100%;overflow:auto;border:1px solid var(--line);border-radius:10px;overscroll-behavior:contain}
.metalDiagram3306{width:100%;box-sizing:border-box;display:grid;gap:4px;padding:8px}
.metalLocation3306{min-width:0;padding:10px;border:1px solid var(--line);border-radius:8px;display:grid;gap:8px;background:rgba(100,140,160,.08)}
.metalLocationHead3306,.metalWarp3306,.metalTarget3306{display:flex;align-items:center;gap:8px;min-width:0;overflow-wrap:anywhere}
.metalWarp3306,.metalTarget3306{padding:8px;border:1px solid var(--line);border-radius:8px}
.metalWarp3306>span{color:#8fcfff;font-size:22px;flex-shrink:0}
.metalTarget3306 svg{flex-shrink:0}
.metalPath3306{border-left:2px dashed #7d9eae;padding:4px 8px;margin-left:18px;display:flex;gap:8px;align-items:center}
.metalPath3306>span{font-size:20px;color:#9cd4e5}
"""
s=s.replace('</style>',css+'</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.107 local-only route diagrams; syntax OK')
