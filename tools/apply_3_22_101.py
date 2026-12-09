#!/usr/bin/env python3
from pathlib import Path
import re, subprocess, tempfile
p=Path("index.html")
s=p.read_text(encoding="utf-8")
def rep(a,b):
    global s
    if s.count(a)!=1: raise RuntimeError("Anchor count: "+str(s.count(a))+" "+a[:100])
    s=s.replace(a,b,1)
rep("const VERSION3280='3.22.100';","const VERSION3280='3.22.101';")
rep("Ver.3.22.100</title>","Ver.3.22.101</title>")
rep("fusionLog3300:[],focus:","fusionLog3300:[],acquisitionLog3301:[],focus:")
rep(" const changed=migrationChanges32125(raw,r.data);",""" r.data.acquisitionLog3301=Object.hasOwn(raw,'acquisitionLog3301')?acqLogClean3301(raw.acquisitionLog3301):[];
 acqSkip3301.add(r.data);
 const changed=migrationChanges32125(raw,r.data);""")
rep(" return replaceBefore3228(next);"," return acqLogReplace3301(next,replaceBefore3228);")
# Undo receipts are already checked against the live state; change only the detached candidate.
for name in ["undoState3189","countUndoState3197"]:
    start=s.index("function "+name+"(")
    end=s.index("\n}",start)
    body=s[start:end]
    anchor=" return stockValid3170(next)?next:null;"
    assert body.count(anchor)==1,name
    body=body.replace(anchor," acqLogUndo3301(next,r);\n"+anchor)
    s=s[:start]+body+s[end:]
rep("if(!replaceState20(next)){atlasDraft3200=oldDraft;","if(!replaceState20(acqLogSource3301(next,'batch'))){atlasDraft3200=oldDraft;")
rep("if(!replaceState20(next)){photoStatus3230(saveIssue3170","if(!replaceState20(acqLogSource3301(next,'photo'))){photoStatus3230(saveIssue3170")
rep('data-fusion-log3300 onclick="openFusionLog3300()">配合履歴</button>',
    'data-fusion-log3300 onclick="openFusionLog3300()">配合履歴</button><button type="button" data-acquisition-log3301 onclick="openAcqLog3301()">追加履歴</button>')
helper=r"""
/* 3.22.101: persisted positive stock changes; fusion rows are read from existing history. */
const acqSkip3301=new WeakSet(),acqSources3301=new WeakMap();
const ACQ_LABELS3301={manual:'所持数登録',direct:'入手登録',batch:'一括登録',photo:'写真登録',update:'所持数更新',fusion:'配合'};
function acqLogSource3301(next,source){acqSources3301.set(next,source);return next;}
function acqLogClean3301(raw){
 if(!Array.isArray(raw)||raw.length>1000)throw Error('追加履歴の形式が不正です');
 return raw.map(r=>{
  if(!r||typeof r.id!=='string'||!M[r.id]||!Number.isSafeInteger(r.before)||!Number.isSafeInteger(r.after)||!count20(r.before)||!count20(r.after)||r.after<=r.before||typeof r.at!=='string'||r.at.length>40||!Object.hasOwn(ACQ_LABELS3301,r.source)||r.source==='fusion')throw Error('追加履歴の内容が不正です');
  return {id:r.id,before:r.before,after:r.after,at:r.at,source:r.source};
 });
}
function acqLogUndo3301(next,r){
 acqSkip3301.add(next);
 if(!r||r.after<=r.before)return;
 const rows=(next.acquisitionLog3301||[]).slice();
 const i=rows.findLastIndex(x=>x.id===r.id&&x.before===r.before&&x.after===r.after);
 if(i>=0)rows.splice(i,1);
 next.acquisitionLog3301=rows;
}
function acqLogReplace3301(next,write){
 if(!next||acqSkip3301.has(next)||!stockValid3170(next)||!jsonEqual3227(next.fusionLog3300,state.fusionLog3300)||!jsonEqual3227(next.history,state.history))return write(next);
 const additions=Object.keys(next.stock).filter(id=>M[id]&&get(next.stock,id)>get(state.stock,id));
 if(!additions.length)return write(next);
 const sig=stateSignature3228(next);
 const cr=countReceipt3197?.sig===sig?countReceipt3197:null,ar=receipt3189?.sig===sig?receipt3189:null;
 const source=acqSources3301.get(next)||(ar?'direct':cr?'manual':'update'),at=new Date().toISOString(),original=next.acquisitionLog3301;
 next.acquisitionLog3301=[...(original||[]),...additions.map(id=>({id,before:get(state.stock,id),after:get(next.stock,id),at,source}))].slice(-1000);
 const updated=stateSignature3228(next);
 if(cr)cr.sig=updated;if(ar)ar.sig=updated;
 try{return write(next);}
 finally{
  // On confirmed failure, restore the detached candidate and prior receipt signature.
  // A post-save display exception must never roll back the already saved live state.
  if(state!==next){next.acquisitionLog3301=original;if(cr)cr.sig=sig;if(ar)ar.sig=sig;}
 }
}
let acqQuery3301='',acqMode3301='all',acqLimit3301=30;
function acqRows3301(s=state,mode='all',query=''){
 const q=String(query).normalize('NFKC').toLowerCase().trim();
 const direct=mode==='fusion'?[]:(s.acquisitionLog3301||[]).slice().reverse();
 const fusion=mode==='direct'?[]:fusionLogCurrent3300(s).slice().reverse().filter(r=>M[r.id]&&r.after[r.id]>r.before[r.id]).map(r=>({id:r.id,before:r.before[r.id],after:r.after[r.id],at:r.at,source:'fusion'}));
 return [...direct,...fusion].sort((a,b)=>b.at.localeCompare(a.at)).filter(r=>!q||M[r.id].n.normalize('NFKC').toLowerCase().includes(q));
}
function acqPaint3301(){
 const host=document.getElementById('acqRows3301');if(!host)return;
 const rows=acqRows3301(state,acqMode3301,acqQuery3301);
 host.innerHTML='<small role="status">'+rows.length+'件</small>'+rows.slice(0,acqLimit3301).map(r=>'<article class="fusionLogCard3300 acqCard3301"><small>'+esc(fusionLogDate3300(r.at))+' ／ '+esc(ACQ_LABELS3301[r.source])+'</small><div class="row">'+art(r.id)+'<div class="grow"><b>'+esc(M[r.id].n)+'</b><small>'+r.before+' → '+r.after+'体</small></div><b class="ok">＋'+(r.after-r.before)+'体</b></div></article>').join('')+(rows.length?'':'<p>該当する追加履歴はありません。</p>')+(rows.length>acqLimit3301?'<button type="button" class="r30full" onclick="acqLimit3301+=30;acqPaint3301()">さらに30件表示</button>':'');
}
function openAcqLog3301(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 acqQuery3301='';acqMode3301='all';acqLimit3301=30;
 body.innerHTML='<section class="fusionLog3300"><button type="button" onclick="openMenu20()">‹ その他</button><h2>モンスター追加履歴</h2><input type="search" id="acqSearch3301" aria-label="モンスター名で検索" placeholder="モンスター名で検索" autocomplete="off" oninput="acqQuery3301=this.value;acqLimit3301=30;acqPaint3301()"><select id="acqMode3301" aria-label="追加方法" onchange="acqMode3301=this.value;acqLimit3301=30;acqPaint3301()"><option value="all">すべて</option><option value="direct">配合以外</option><option value="fusion">配合</option></select><div id="acqRows3301"></div><small>配合以外の履歴はこの版から記録（最大1,000件）。配合は既存の配合履歴を参照。</small></section>';
 acqPaint3301();return true;
}
"""
rep("\nload20();\nwindow.PlannerTest=", "\n"+helper+"\nload20();\nwindow.PlannerTest=")
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if script.strip():
            js=Path(d)/("%d.js"%i);js.write_text(script,encoding="utf-8")
            subprocess.run(["node","--check",str(js)],check=True)
p.write_text(s,encoding="utf-8")
print("3.22.101 acquisition history patch applied; syntax OK.")
