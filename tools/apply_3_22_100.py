#!/usr/bin/env python3
from pathlib import Path
import re, subprocess, tempfile
p=Path("index.html")
s=p.read_text(encoding="utf-8")
def rep(a,b):
    global s
    if s.count(a)!=1: raise RuntimeError("Anchor count: "+str(s.count(a))+" "+a[:100])
    s=s.replace(a,b,1)
rep("const VERSION3280='3.22.99';","const VERSION3280='3.22.100';")
rep("Ver.3.22.99</title>","Ver.3.22.100</title>")
# Store compact count deltas in the same transactional state, not a separate localStorage key.
rep("regionLimit:5,history:[],focus:","regionLimit:5,history:[],fusionLog3300:[],focus:")
rep("const r=validateBefore32125(raw),changed=migrationChanges32125(raw,r.data);",
    """const r=validateBefore32125(raw);
 r.data.fusionLog3300=Object.hasOwn(raw,'fusionLog3300')?fusionLogClean3300(raw.fusionLog3300):fusionLogSeed3300(r.data.history);
 const changed=migrationChanges32125(raw,r.data);""")
rep("function appendHistory3228(s,h){s.history=sealHistory3228([...s.history,h].slice(-30));}",
    """function appendHistory3228(s,h){
 const row=fusionLogRow3300(h);
 if(!row)throw Error('配合ログの数量が不正');
 const logs=fusionLogCurrent3300(s);
 s.history=sealHistory3228([...s.history,h].slice(-30));
 s.fusionLog3300=[...logs,row].slice(-1000);
}""")
# Both undo helpers must remove the matching log only after detached clone.
old=" next.history.pop();"
assert s.count(old)==2, s.count(old)
s=s.replace(old," fusionLogUndo3300(next,next.history.at(-1));\n next.history.pop();")
helper=r"""
/* Ver.3.22.100: read-only compact fusion history. 30 undo snapshots remain unchanged. */
function fusionLogRow3300(h){
 if(!h||typeof h.id!=='string'||!validKey(h.id)||!isRecord20(h.before)||!isRecord20(h.after))return null;
 const keys=Object.keys(h.before);
 if(!keys.includes(h.id)||keys.length!==Object.keys(h.after).length||keys.length>3||!keys.every(k=>validKey(k)&&Object.hasOwn(h.after,k)&&count20(h.before[k])&&count20(h.after[k])))return null;
 const used=[];
 for(const k of keys){
  const n=h.before[k]-h.after[k]+Number(k===h.id);
  if(!Number.isInteger(n)||n<0||n>2)return null;
  for(let i=0;i<n;i++)used.push(k);
 }
 if(used.length!==2)return null;
 const at=typeof h.at==='string'?h.at.slice(0,40):'';
 return {id:h.id,at,before:Object.fromEntries(keys.map(k=>[k,h.before[k]])),after:Object.fromEntries(keys.map(k=>[k,h.after[k]]))};
}
function fusionLogClean3300(raw){
 if(!Array.isArray(raw)||raw.length>1000)throw Error('配合ログの形式が不正です');
 return raw.map(h=>{const row=fusionLogRow3300(h);if(!row)throw Error('配合ログの数量が不正です');return row;});
}
function fusionLogSeed3300(history){return (history||[]).map(fusionLogRow3300).filter(Boolean).slice(-1000);}
function fusionLogCurrent3300(s){
 return Array.isArray(s.fusionLog3300)&&s.fusionLog3300.length?s.fusionLog3300:fusionLogSeed3300(s.history);
}
function fusionLogParents3300(h){
 return Object.keys(h.before).flatMap(k=>Array.from({length:h.before[k]-h.after[k]+Number(k===h.id)},()=>k));
}
function fusionLogUndo3300(s,h){
 const logs=fusionLogCurrent3300(s).slice(),r=fusionLogRow3300(h);
 if(r){const i=logs.findLastIndex(x=>jsonEqual3227(x,r));if(i>=0)logs.splice(i,1);}
 s.fusionLog3300=logs;
}
let fusionLogQuery3300='',fusionLogLimit3300=30;
function fusionLogRows3300(s=state,q=''){
 const query=String(q).normalize('NFKC').toLowerCase().trim();
 return fusionLogCurrent3300(s).slice().reverse().filter(h=>!query||[h.id,...fusionLogParents3300(h)].some(id=>String(node(id)?.n||id).normalize('NFKC').toLowerCase().includes(query)));
}
function fusionLogDate3300(at){
 const d=new Date(at);
 return Number.isFinite(d.getTime())?d.toLocaleString('ja-JP',{year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false}):'日時不明';
}
function fusionLogCard3300(h){
 const ps=fusionLogParents3300(h),unit=(id,delta)=>'<div class="fusionLogUnit3300">'+art(id)+'<b>'+esc(node(id)?.n||id)+'</b><small class="'+(delta<0?'warn':'ok')+'">'+(delta<0?'−1体':'＋1体')+'</small></div>';
 return '<article class="fusionLogCard3300"><small>'+esc(fusionLogDate3300(h.at))+'</small><div class="fusionLogPair3300">'+unit(ps[0],-1)+'<span>＋</span>'+unit(ps[1],-1)+'<span>→</span>'+unit(h.id,1)+'</div><details><summary>配合前後の所持数</summary>'+Object.keys(h.before).map(id=>'<small>'+esc(node(id)?.n||id)+'：'+h.before[id]+' → '+h.after[id]+'体</small>').join('')+'</details></article>';
}
function fusionLogPaint3300(){
 const host=document.getElementById('fusionLogRows3300');if(!host)return;
 const rows=fusionLogRows3300(state,fusionLogQuery3300),all=fusionLogCurrent3300(state).length;
 host.innerHTML='<small role="status">'+rows.length+' / '+all+'件</small>'+rows.slice(0,fusionLogLimit3300).map(fusionLogCard3300).join('')+(rows.length?'':'<p>該当する配合履歴はありません。</p>')+(rows.length>fusionLogLimit3300?'<button type="button" class="r30full" onclick="fusionLogLimit3300+=30;fusionLogPaint3300()">さらに30件表示</button>':'');
}
function openFusionLog3300(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 fusionLogQuery3300='';fusionLogLimit3300=30;
 body.innerHTML='<section class="fusionLog3300"><button type="button" onclick="openMenu20()">‹ その他</button><h2>配合履歴</h2><input type="search" id="fusionLogSearch3300" aria-label="親・子の名前で検索" placeholder="親・子の名前で検索" autocomplete="off" oninput="fusionLogQuery3300=this.value;fusionLogLimit3300=30;fusionLogPaint3300()"><div id="fusionLogRows3300"></div><small>閲覧用：最大1,000件 ／ 取消用：直近30件</small></section>';
 fusionLogPaint3300();return true;
}
"""
# Function declarations are hoisted before startup load.
rep("\nload20();\nwindow.PlannerTest=", "\n"+helper+"\nload20();\nwindow.PlannerTest=")
# Add an action to the actual Other group, with no new tab or state mutation.
rep("const body='<div class=\"menu-grid20\">'+rows.map(([k,t,action])=>",
    "const body='<div class=\"menu-grid20\">'+(name==='その他'?'<button type=\"button\" data-fusion-log3300 onclick=\"openFusionLog3300()\">配合履歴</button>':'')+rows.map(([k,t,action])=>")
# Keep CSS local to this component.
css="""
.fusionLog3300{display:grid;gap:10px}
.fusionLog3300 input{width:100%;box-sizing:border-box}
.fusionLogCard3300{margin:8px 0;padding:10px;border:1px solid #35445b;border-radius:12px}
.fusionLogPair3300{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1fr);align-items:center;gap:4px;text-align:center}
.fusionLogUnit3300{min-width:0;display:flex;flex-direction:column;align-items:center;gap:3px}
.fusionLogUnit3300 b{font-size:11px;overflow-wrap:anywhere;line-height:1.3}
.fusionLogUnit3300 small{font-size:11px}
.fusionLogCard3300 details small{display:block}
"""
s=s.replace("</style>",css+"</style>",1)
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if script.strip():
            js=Path(d)/("%d.js"%i);js.write_text(script,encoding="utf-8")
            subprocess.run(["node","--check",str(js)],check=True)
p.write_text(s,encoding="utf-8")
print("3.22.100 history patch applied; syntax OK.")
