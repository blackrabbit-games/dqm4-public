#!/usr/bin/env python3
"""Apply the 3.22.98 patch to the exact 3.22.97 baseline; fail closed."""
from pathlib import Path
import json, re, subprocess, tempfile

p=Path("index.html")
s=p.read_text(encoding="utf-8")
if "const VERSION3280='3.22.97';" not in s:
    raise SystemExit("Unexpected base version")
def rep(old,new):
    global s
    if s.count(old)!=1:
        raise RuntimeError("Anchor count %d: %s"%(s.count(old),old[:120]))
    s=s.replace(old,new,1)

# Reuse the actual worker's rule generator, without runtime eval.
m=re.search(r'^const SIX_WORKER_SOURCE3272=(.+);$',s,re.M)
assert m
worker=json.loads(m.group(1))
rule=worker[worker.index("function sixRuleData3272("):worker.index("function sixPass3272(")]
rule=rule.replace("function sixRuleData3272(","function sixRuleData3298(",1)
helper=r"""
/* 3.22.98: shared stable slots, exact rule checks, and live inventory. */
const it3298RuleData=(()=>{const c=sixCatalog3272();return sixRuleData3298(c.M,c.normal,c.special,c.four);})();
const it3298RuleCache=new Map(),it3298Selected=new Map();
let it3298Scope=0,it3298Snap=null,it3298RoutesMemo=new Map();
function it3298WithSnapshot(fn){
 if(it3298Scope++)try{return fn();}finally{it3298Scope--;}
 try{try{it3298Snap=sixSnapshot3272();}catch(e){it3298Snap=null;}it3298RoutesMemo=new Map();return fn();}
 finally{it3298Scope--;it3298Snap=null;it3298RoutesMemo.clear();}
}
function it3298Snapshot(){
 if(it3298Scope){if(!it3298Snap)throw Error('invalid inventory');return it3298Snap;}
 return sixSnapshot3272();
}
function it3298Ready(snap){return !!sixView3272.result&&!sixView3272.pending&&!sixView3272.error&&sixView3272.key===snap.key;}
function it3298RulesOK(n){
 if(!n||!Array.isArray(n.children)||(!M[n.id]&&!group3183(n.id)))return false;
 if(!n.children.length)return true;
 const parents=n.children.map(c=>c.id),pair=parents.slice().sort().join(','),stage=stage30();
 const key=JSON.stringify([stage,n.id,pair]);
 let rules=it3298RuleCache.get(key);
 if(!rules){
  const ids=[...new Set(parents)];
  rules=[...it3298RuleData.rules(n.id,ids,stage)].filter(r=>r.parents.slice().sort().join(',')===pair);
  if(parents.length===2&&parents.every(id=>M[id])&&M[n.id]){
   const families=AF_FAMILIES3268.map(f=>ids.filter(id=>family15(id)===f));
   for(const r of afPairs3268(n.id,{families})){
    if(r.parents.slice().sort().join(',')===pair&&['source','normal','special'].includes(r.source))
     rules.push({parents:r.parents,req:r.req||0,conditional:!!r.req||(M[n.id].r==='X'&&stage<3),label:r.label});
   }
  }
  if(it3298RuleCache.size>=4096)it3298RuleCache.clear();
  it3298RuleCache.set(key,rules);
 }
 return rules.some(r=>(r.req||0)===(n.req||0)&&(!r.conditional||!!(n.ruleConditional??n.conditional))&&(!n.label||r.label===n.label))&&n.children.every(it3298RulesOK);
}
function it3298Choice(rows){
 if(!rows.length)return -1;
 const id=rows[0].id,p=it3298Selected.get(id);
 let i=p?rows.findIndex(r=>r.n.key===p.key):-1;
 if(i<0&&p)i=rows.findIndex(r=>r.slot===p.slot);
 if(i<0)i=0;
 if(p)it3298Selected.set(id,{slot:rows[i].slot,key:rows[i].n.key});
 return i;
}
function it3298Choose(rows,slot){
 const r=rows.find(x=>x.slot===slot);
 if(!r)return false;
 it3298Selected.set(r.id,{slot:r.slot,key:r.n.key});return true;
}
function it3298ChooseId(id,slot){
 const stock=it3291Stock();return !!stock&&it3298Choose(it3291Routes(id,stock),slot);
}
function sixRouteList3272(id){
 const stock=it3291Stock();return stock?it3291Routes(id,stock).map(r=>r.n):[];
}
"""
rep("function it3297Direct(id){",rule+helper+"\nfunction it3297Direct(id){")
rep("let snap;try{snap=sixSnapshot3272();}catch(e){return [];}\n if(it3297Live", "let snap;try{snap=it3298Snapshot();}catch(e){return [];}\n if(it3297Live")
rep("function sixRouteList3272(id){\n const r=sixView3272.result", "function sixRawRouteList3298(id){\n const r=sixView3272.result")
rep("function it3297Valid(n,id,stock){const a=auditRoute3287(n,stock);return n.id===id&&n.depth>=1&&n.depth<=6&&a?.valid&&a.missing===0;}",
    "function it3297Valid(n,id,stock){if(!n||n.id!==id||n.depth<1||n.depth>6)return false;const a=auditRoute3287(n,stock);return !!(a?.valid&&a.missing===0&&it3298RulesOK(n));}")
rep("function it3297Slots(id,stock,fresh){","function it3297Slots(id,stock,fresh,persist=true){")
rep("if(!add(i,{id,n,reason}))repairs.push({i,n,reason});","if(!add(i,{id,n,reason})&&n.id===id&&it3298RulesOK(n))repairs.push({i,n,reason});")
rep("if(rows.length||old)it3297Save(id,rows);","if(persist&&(rows.length||old))it3297Save(id,rows);")
rep("function it3297Forget(id){it3297Memory.delete(id);","function it3297Forget(id){it3298Selected.delete(id);it3298RoutesMemo.delete(id);it3297Memory.delete(id);")
rep("""function it3291Routes(id,stock){
 const fresh=routeChoices3289([...sixRouteList3272(id),...it3297DirectNodes(id,stock)].filter(n=>it3297Valid(n,id,stock)));
 return it3297Slots(id,stock,fresh);
}""","""function it3291Routes(id,stock){
 let snap;try{snap=it3298Snapshot();}catch(e){return [];}
 if(!M[id]||!stock)return [];
 if(it3298Scope&&it3298RoutesMemo.has(id))return it3298RoutesMemo.get(id);
 const ready=it3298Ready(snap);
 const fresh=routeChoices3289([...(ready?sixRawRouteList3298(id):[]),...it3297DirectNodes(id,stock)].filter(n=>it3297Valid(n,id,stock)));
 const rows=it3297Slots(id,stock,ready?fresh:fresh.map(r=>({...r,reason:'直接配合候補'})),ready);
 if(it3298Scope)it3298RoutesMemo.set(id,rows);
 return rows;
}""")
rep("function it3291Stock(){try{const snap=sixSnapshot3272();return snap.key===sixView3272.key&&!sixView3272.pending&&!sixView3272.error&&sixView3272.result?snap.stock:null;}catch(e){return null;}}",
    "function it3291Stock(){try{return it3298Snapshot().stock;}catch(e){return null;}}")
rep("const n=rows[index].n,a=auditRoute3287(n,sixSnapshot3272().stock);",
    "index=it3298Choice(rows);if(index<0)return '';const n=rows[index].n,a=auditRoute3287(n,it3298Snapshot().stock);")
rep("""+'="'+i+'" aria-pressed="'+(i===index)+'">No.'+(r.slot+1)+(r.slot===0?' おすすめ':'')""",
    """+'="'+r.slot+'" data-it3298-target="'+esc(r.id)+'" aria-pressed="'+(i===index)+'">No.'+(r.slot+1)+(r.slot===0&&r.reason==='おすすめ'?' おすすめ':'')""")
rep("const index=x.mode==='route'?Math.min(x.rows.length-1,Math.max(0,x.choice)):0;",
    "const index=x.mode==='route'?it3298Choice(x.rows):0;")
rep("const sig=JSON.stringify([x.mode,index,x.rows?.map(r=>r.n.key),sixView3272.key,!!stock]);",
    "const sig=JSON.stringify([x.mode,index,x.rows?.map(r=>[r.slot,r.n.key,r.reason]),sixView3272.key,!!stock]);")
rep("it3291View.open.set(k,Number(choice.dataset.it3291Choice));it3291Paint();",
    "it3298ChooseId(choice.dataset.it3298Target,Number(choice.dataset.it3291Choice));it3291View.open.set(k,Number(choice.dataset.it3291Choice));it3291Paint();")
rep("if(rows[i])slot.innerHTML=it3291Panel(rows,i,true);","if(it3298Choose(rows,i))slot.innerHTML=it3291Panel(rows,i,true);")
# Preserve selections in the separate six-generation detail screen.
rep("function sixRoute3272(i){const l=sixRouteList3272(sixView3272.selected);if(i<0||i>=l.length)return;sixView3272.route=i;sixPaint3272();}",
    "function sixRoute3272(i){if(it3298ChooseId(sixView3272.selected,i)){sixView3272.route=i;sixPaint3272();}}")
rep(""" const id=sixView3272.selected,r=sixView3272.result;if(!id||!r?.reach.has(id))return '';
 const l=sixRouteList3272(id);if(!l.length)return '';
 const route=l[Math.min(l.length-1,sixView3272.route)],page=Math.min(Math.floor((l.length-1)/5),sixView3272.routePage),start=page*5;""",
    """ const id=sixView3272.selected,stock=it3291Stock();if(!id||!stock)return '';
 const rows=it3291Routes(id,stock),index=it3298Choice(rows);if(index<0)return '';
 const l=rows.map(r=>r.n),route=rows[index].n;""")
start=s.index(" h+='<div class=\"sixPager\">",s.index("function sixDetail3272(){"))
end=s.index(" h+=summaryRoute3287(route,true)",start)
s=s[:start]+r""" h+=rows.map((r,i)=>{const n=r.n;return '<button type="button" class="sixRoute '+(i===index?'primary':'')+'" aria-pressed="'+(i===index)+'" onclick="sixRoute3272('+r.slot+')">No.'+(r.slot+1)+' '+esc(r.reason)+' ／ '+n.depth+'世代 ／ '+n.steps+'回 ／ 最高 '+esc(routeMaxRank3289(n))+(n.conditional?' ／ 条件確認':'')+'</button>';}).join('');
"""+s[end:]
rep("if(v.pending){body.innerHTML='<small role=\"status\">最大6世代を探索中… 所持数によって時間がかかります。</small>",
    "if(v.pending){body.innerHTML=sixDetail3272()+'<small role=\"status\">最大6世代を探索中… 所持数によって時間がかかります。</small>")
rep("if(!r){body.innerHTML='';return;}","if(!r){body.innerHTML=sixDetail3272();return;}")
rep(" const v=sixView3272;\n if(v.error)return {text:'判定できません',kind:'error'};",
    " const v=sixView3272,live=it3297DirectKind(id);\n if(live)return {text:live==='ready'?'配合可':'条件付き',kind:live,depth:1};\n const stock=it3291Stock(),retained=stock?it3291Routes(id,stock)[0]?.n:null;\n if(retained)return {text:retained.depth+'世代'+(retained.conditional?'・条件':''),kind:retained.conditional?'conditional':'ready',depth:retained.depth};\n if(v.error)return {text:'判定できません',kind:'error'};")
rep("if(!M[id]||!sixView3272.result?.reach.has(id))return false;\n try{if(sixSnapshot3272().key!==sixView3272.key){sixRefresh3272();return false;}}catch(e){sixRefresh3272();return false;}",
    "if(!M[id]||!sixRouteList3272(id).length)return false;\n try{if(sixSnapshot3272().key!==sixView3272.key)sixRefresh3272();}catch(e){return false;}")
rep("openFusion3282('six');sixSelect3272(id);return true;","openFusion3282('six');sixView3272.selected=id;sixPaint3272();return true;")
rep("if(direct.length)return {complete:true,rows:routeChoices3289(direct)};",
    "if(direct.length)return {complete:true,rows:routeList===sixRouteList3272?it3291Routes(target,stock):routeChoices3289(direct)};")
rep("const idx=Math.min(rows.length-1,Math.max(0,routeView3278.index)),n=rows[idx].n;",
    "const idx=candidates.complete&&rows.every(r=>Number.isInteger(r.slot))?it3298Choice(rows):Math.min(rows.length-1,Math.max(0,routeView3278.index)),n=rows[idx].n;")
rep("function routePriorityIndex3278(i){routeView3278.auto=false;routeView3278.index=Math.max(0,i|0);routePriorityPaint3278();}",
    "function routePriorityIndex3278(i){routeView3278.auto=false;routeView3278.index=Math.max(0,i|0);const target=document.querySelector('#main [data-route-priority3278]')?.dataset.routePriority3278;if(target)it3298ChooseId(target,i);routePriorityPaint3278();}")
rep("""'<option value="'+i+'" '+(i===idx?'selected':'')+'>No.'+(i+1)""",
    """'<option value="'+(rows[i].slot??i)+'" '+(i===idx?'selected':'')+'>No.'+((rows[i].slot??i)+1)""")
rep("sixPaint3272=function(){it3291PaintBefore();it3291Paint();};",
    "sixPaint3272=function(){return it3298WithSnapshot(()=>{it3291PaintBefore();it3291Paint();});};")
rep("Object.assign(window.PlannerTest,{it3291Routes,it3291Paint,routeShorten3293,it3297Direct,it3297DirectKind,it3297Pack,it3297Unpack,it3297Slots,it3297Forget});",
    "Object.assign(window.PlannerTest,{it3291Routes,it3291Paint,routeShorten3293,it3297Direct,it3297DirectKind,it3297Pack,it3297Unpack,it3297Slots,it3297Forget,it3298RulesOK,it3298Choice,it3298Choose});")
s=s.replace("Ver.3.22.97</title>","Ver.3.22.98</title>").replace("const VERSION3280='3.22.97';","const VERSION3280='3.22.98';")

# Once a numbered list is actually shown, keep its valid provisional slots
# until the full search can save them; background status scans do not pin.
rep("const it3298RuleCache=new Map(),it3298Selected=new Map();",
    "const it3298RuleCache=new Map(),it3298Selected=new Map(),it3298Provisional=new Map();")
rep("function it3298ChooseId(id,slot){",
    """function it3298PinVisible(rows){
 if(!rows.length)return;
 const id=rows[0].id;
 it3298Provisional.set(id,{stage:stage30(),rows:rows.map(r=>({slot:r.slot,reason:r.reason,n:it3297Pack(r.n)}))});
}
function it3298ChooseId(id,slot){""")
rep("function it3297Forget(id){it3298Selected.delete(id);",
    "function it3297Forget(id){it3298Provisional.delete(id);it3298Selected.delete(id);")
rep(" // Repair only invalid slots, after protecting every valid retained candidate.",
    """ const provisional=it3298Provisional.get(id);
 if(provisional?.stage===stage30())for(const r of provisional.rows){
  if(slots[r.slot])continue;
  try{add(r.slot,{id,reason:r.reason,n:it3297Unpack(r.n,stock)});}catch(e){}
 }
 // Repair only invalid slots, after protecting every valid retained candidate.""")
rep("for(const {i,n,reason} of repairs){const short=routeShorten3293(n,stock,M,true);add(i,{id,n:short,reason});}",
    "for(const {i,n,reason} of repairs){if(slots[i])continue;const short=routeShorten3293(n,stock,M,true);add(i,{id,n:short,reason});}")
rep("if(persist&&(rows.length||old))it3297Save(id,rows);",
    "if(persist){if(rows.length||old)it3297Save(id,rows);it3298Provisional.delete(id);}")
rep("index=it3298Choice(rows);if(index<0)return '';const n=rows[index].n,",
    "index=it3298Choice(rows);if(index<0)return '';if(!it3298Ready(it3298Snapshot()))it3298PinVisible(rows);const n=rows[index].n,")
rep("const l=rows.map(r=>r.n),route=rows[index].n;",
    "if(!it3298Ready(it3298Snapshot()))it3298PinVisible(rows);const l=rows.map(r=>r.n),route=rows[index].n;")

# Syntax-check every inline executable script before changing the baseline.
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if not script.strip(): continue
        js=Path(d)/("%d.js"%i)
        js.write_text(script,encoding="utf-8")
        subprocess.run(["node","--check",str(js)],check=True)
p.write_text(s,encoding="utf-8")
print("Applied 3.22.98; inline JavaScript syntax check passed.")
