from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('Ver.3.22.108</title>','Ver.3.22.109</title>')
rep("const VERSION3280='3.22.108';","const VERSION3280='3.22.109';")
rep('<button type="button" data-scout-guide3308 onclick="openScoutGuide3308()">スカウト特化育成</button>','<button type="button" data-scout-guide3308 onclick="openScoutGuide3308()">スカウト特化育成</button><button type="button" data-one-more3309 onclick="openOneMore3309()">あと1体で配合</button>')
rep('\nload20();\nwindow.PlannerTest=',r"""
/* Independent one-capture comparisons; authoritative two-parent rules only. */
function oneMoreRows3309(s=state,p=plan){
 const ids=Object.keys(M),families=AF_FAMILIES3268.map(f=>ids.filter(id=>family15(id)===f));
 const ctx={families},records=reverseRecords32128(s),reserve=effectiveReserve(),free=new Map(),rows=new Map(),ready=new Set();
 const rank=id=>RANKS.indexOf(M[id]?.r);
 for(const id of ids)free.set(id,reversePool3201(id,s,p,reserve,records.get(id)||[]).free);
 for(const child of ids){
  if(get(s.stock,child)>0||reverseUnlock3201(child,s))continue;
  const alternatives=[];
  for(const r of afPairs3268(child,ctx)){
   if(r.req||!['source','normal','special'].includes(r.source)||r.parents.length!==2||r.parents.some(id=>!M[id]||id===child))continue;
   const [a,b]=r.parents,fa=free.get(a)||0,fb=free.get(b)||0;
   if(a===b?fa>=2:fa>=1&&fb>=1){ready.add(child);break;}
   const missing=a===b?(fa===1?a:null):fa===0&&fb>=1?a:fb===0&&fa>=1?b:null;
   if(!missing)continue;
   // Capturing one copy must actually leave enough unprotected material.
   if(get(s.stock,missing)>=99999)continue;
   const current=reversePool3201(missing,s,p,reserve,records.get(missing)||[]);
   if(current.protect>current.n||Math.max(get(s.goals,missing),get(reserve,missing),current.locked)>current.n)continue;
   const partner=missing===a?b:a;
   alternatives.push({id:child,missing,partner});
  }
  if(ready.has(child))continue;
  for(const x of alternatives){
   if(!rows.has(x.missing))rows.set(x.missing,new Map());
   const group=rows.get(x.missing),old=group.get(child);
   if(!old||rank(x.partner)<rank(old.partner)||rank(x.partner)===rank(old.partner)&&Number(x.partner)<Number(old.partner))group.set(child,x);
  }
 }
 return [...rows].map(([id,children])=>({id,children:[...children.values()].sort((a,b)=>Number(a.id)-Number(b.id))})).filter(r=>r.children.length).sort((a,b)=>b.children.length-a.children.length||rank(a.id)-rank(b.id)||Number(a.id)-Number(b.id));
}
let oneMoreData3309=[],oneMoreQuery3309='',oneMoreLimit3309=20;
function oneMorePaint3309(){
 const host=document.getElementById('oneMoreRows3309');if(!host)return;
 const q=normalize30(oneMoreQuery3309);
 const rows=oneMoreData3309.filter(r=>!q||normalize30(M[r.id].n).includes(q)||r.children.some(x=>normalize30(M[x.id].n).includes(q)));
 host.innerHTML='<small>'+rows.length+'種</small>'+rows.slice(0,oneMoreLimit3309).map(r=>{
 const loc=allLoc(M[r.id]).filter(Boolean).slice(0,3).join(' ／ ');
 return '<article class="panel"><div class="row">'+art(r.id)+'<div class="grow"><b>'+esc(M[r.id].n)+'</b><small>'+esc(M[r.id].r)+'ランク／所持 '+get(state.stock,r.id)+'体</small><small>'+esc(loc||'直接入手：情報未確認')+'</small></div><strong class="ok">+'+r.children.length+'種</strong></div><details><summary>配合候補 '+r.children.length+'種</summary>'+r.children.map(x=>'<div class="row oneMorePair3309">'+art(x.id)+'<div class="grow"><b>'+esc(M[x.id].n)+'</b><small>'+esc(M[r.id].n)+' × '+esc(M[x.partner].n)+'</small></div></div>').join('')+'</details></article>';
 }).join('')+(rows.length?'':'<p>該当なし</p>')+(rows.length>oneMoreLimit3309?'<button type="button" onclick="oneMoreLimit3309+=20;oneMorePaint3309()">さらに20件</button>':'');
}
function openOneMore3309(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 body.innerHTML='<section class="metalGuide3304 oneMore3309"><button type="button" onclick="openMenu20()">‹ その他</button><h2>あと1体で配合</h2><small>未所持の子／2体配合／保護素材除外。候補は個別試算（同時作成不可の場合あり）。親Lv10以上。</small><input type="search" aria-label="素材・完成モンスター検索" placeholder="素材・完成モンスター名" oninput="oneMoreQuery3309=this.value;oneMoreLimit3309=20;oneMorePaint3309()"><button type="button" onclick="openOneMore3309()">再計算</button><div id="oneMoreRows3309">計算中</div></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;
 oneMoreQuery3309='';oneMoreLimit3309=20;
 if(atlasFusionBlock3267()){document.getElementById('oneMoreRows3309').textContent=atlasFusionBlock3267();return false;}
 if(!Number.isInteger(state.roadStage30)){document.getElementById('oneMoreRows3309').textContent='攻略で進行地方を設定';return false;}
 oneMoreData3309=oneMoreRows3309();oneMorePaint3309();return true;
}

load20();
window.PlannerTest=""")
s=s.replace('</style>','.oneMore3309 #oneMoreRows3309{display:grid;gap:8px;min-width:0}.oneMore3309 .grow{min-width:0;overflow-wrap:anywhere}.oneMore3309 .oneMorePair3309{padding:6px 0;border-top:1px solid var(--line)}.oneMore3309 summary{padding:6px 0;cursor:pointer}</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.109 one-more guide; syntax OK')
