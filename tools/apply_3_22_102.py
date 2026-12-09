#!/usr/bin/env python3
from pathlib import Path
import re, subprocess, tempfile
p=Path("index.html")
s=p.read_text(encoding="utf-8")
def rep(a,b):
    global s
    if s.count(a)!=1: raise RuntimeError("Anchor count: "+str(s.count(a))+" "+a[:100])
    s=s.replace(a,b,1)
rep("const VERSION3280='3.22.101';","const VERSION3280='3.22.102';")
rep("Ver.3.22.101</title>","Ver.3.22.102</title>")
# The existing six-generation route, ranking and registration remain authoritative.
a=s.index("function sixDetail3272(){")
b=s.index("\nfunction sixPaint3272(){",a)
s=s[:a]+r"""/* 3.22.102: progressive, width-bounded fusion view. Only one branch per level opens. */
let sixCompact3302={key:'',route:null,wanted:[],open:[]};
function sixCompactNode3302(n,root=false){
 const held=get(state.stock,n.id)>0,has=!!n.children.length,ready=!!routePair3278(n);
 const group=group3183(n.id),skills=root||group?[]:treeSkillCandidates3244({ref:{id:n.id}}).filter(x=>sixCompact3302.wanted.includes(x.name));
 const actual=group&&!has?(state.individuals||[]).find(x=>x.species===n.id&&!x.lock&&!x.goal&&lineageValid3183(x)&&(x.lv===''||x.lv==null||Number(x.lv)>=10))?.lineage3183?.actual:null;
 const kind=held?'held':ready?'ready':has?(n.conditional?'conditional':'ready'):'none';
 const status=ready?'配合可':has?n.depth+'世代'+(n.conditional?'・条件':''):held?'所持':'未所持';
 return '<div class="sixCompactCard3302" data-kind="'+kind+'" data-monster3302="'+esc(n.id)+'" title="'+esc(sixName3272(n.id))+'">'+art(actual||n.id)+'<b>'+esc(sixName3272(n.id))+'</b><small class="sixCompactState3302"><span class="'+(held?'it3242check':'it3242cross')+'">'+(held?'✓':'×')+'</span>'+(skills.length?'<span class="sixCompactSkill3302" title="'+esc(skills.map(x=>x.name).join('、'))+'">◇</span>':'')+'<span>'+esc(status)+'</span></small></div>';
}
function sixCompactLevel3302(n,path=[],level=0){
 const ch=n.children||[];if(!ch.length)return '';
 const chosen=sixCompact3302.open[level],open=Number.isInteger(chosen)&&chosen>=0&&chosen<ch.length&&ch[chosen].children.length;
 const cards=ch.map((c,i)=>{
  const active=open&&chosen===i,p=path.concat(i).join('.');
  return '<div class="sixCompactChild3302"><span class="sixCompactRole3302">'+(ch.length===4?'祖父母'+(i+1):'親'+(i+1))+'</span>'+sixCompactNode3302(c)+(c.children.length?'<button type="button" class="sixCompactToggle3302" data-six-compact-path="'+p+'" aria-expanded="'+!!active+'" aria-label="'+esc(sixName3272(c.id))+' の親を'+(active?'閉じる':'展開')+'">'+(active?'−':'＋')+'</button>':'')+'</div>';
 });
 const anchor=open?(chosen+.5)*100/ch.length:50;
 return '<div class="sixCompactLevel3302" data-six-level3302="'+level+'"><div class="sixCompactFork3302" style="--n:'+ch.length+';--edge:'+50/ch.length+'%">'+cards.join('')+'</div>'+(open?'<div class="sixCompactContinuation3302" style="--anchor:'+anchor+'%"><div class="sixCompactLine3302"></div><div class="sixCompactCaption3302">'+esc(sixName3272(ch[chosen].id))+' の親</div>'+sixCompactLevel3302(ch[chosen],path.concat(chosen),level+1)+'</div>':'')+'</div>';
}
function sixCompactHTML3302(route,wanted){
 if(sixCompact3302.key!==route.key){sixCompact3302.open=[];sixCompact3302.key=route.key;}
 sixCompact3302.route=route;sixCompact3302.wanted=wanted;
 return '<div class="sixCompact3302" data-six-compact-tree><div class="sixCompactRoot3302"><span class="sixCompactRole3302">配合対象</span>'+sixCompactNode3302(route,true)+'</div>'+sixCompactLevel3302(route)+'</div>';
}
function sixCompactToggle3302(path){
 const parts=String(path).split('.').map(Number),root=sixCompact3302.route;
 if(!root||!parts.length||parts.some(i=>!Number.isInteger(i)||i<0))return false;
 let n=root;for(const i of parts){n=n.children?.[i];if(!n)return false;}
 if(!n.children.length)return false;
 const level=parts.length-1,was=parts.every((i,j)=>sixCompact3302.open[j]===i);
 sixCompact3302.open=was?parts.slice(0,-1):parts;
 const el=document.querySelector('#sixDetail3272 [data-six-compact-tree]');if(!el)return false;
 // Replace only the tree, not route selection, search, or registration.
 el.outerHTML=sixCompactHTML3302(root,sixCompact3302.wanted);
 return true;
}
document.addEventListener('click',e=>{
 const b=e.target.closest?.('#sixDetail3272 [data-six-compact-path]');
 if(b)sixCompactToggle3302(b.dataset.sixCompactPath);
});
function sixDetail3272(){
 const id=sixView3272.selected,stock=it3291Stock();if(!id||!stock)return '';
 const rows=it3291Routes(id,stock),index=it3298Choice(rows);if(index<0)return '';
 if(!it3298Ready(it3298Snapshot()))it3298PinVisible(rows);const route=rows[index].n;
 const skills=sixSkillNames3272(id),req=Object.entries(route.need).map(([k,n])=>esc(sixName3272(k))+' ×'+n).join(' ／ ');
 let h='<section class="panel sixCompactDetail3302" id="sixDetail3272"><div class="sixCompactHead3302"><b>'+esc(sixName3272(id))+'</b><button type="button" onclick="sixView3272.selected=null;sixCompact3302.open=[];sixCompact3302.key=&#39;&#39;;sixPaint3272()">閉じる</button></div>';
 h+='<label class="sixCompactChoice3302"><select aria-label="配合候補" onchange="sixRoute3272(Number(this.value))">'+rows.map((r,i)=>'<option value="'+r.slot+'" '+(i===index?'selected':'')+'>No.'+(r.slot+1)+' '+esc(r.reason)+' ／ '+r.n.depth+'世代・'+r.n.steps+'回'+(r.n.conditional?'・条件':'')+'</option>').join('')+'</select></label>';
 h+=sixCompactHTML3302(route,sixWanted3272(id,skills));
 h+='<div class="sixCompactActions3302">'+routeNextSteps3278(route)+'</div><details class="sixCompactInfo3302"><summary>配合経路の詳細・必要素材</summary>'+summaryRoute3287(route,true)+'<small>'+req+'</small><small>おすすめスキル：'+(skills.length?skills.map(esc).join(' ／ '):'収録情報なし')+'</small><small class="sixLegend3286">緑：所持 ／ 青：配合経路あり ／ 赤：未所持 ／ ◇：継承候補</small>'+routeHighWarning3290(route)+(route.conditional?'<small class="warn">条件付きルート：＋値・系譜・成立を確認。</small>':'')+'</details></section>';
 return h;
}
"""+s[b:]
# Move selected target above counts and result list, scroll to the selected detail.
rep("document.getElementById('sixDetail3272')?.scrollIntoView({block:'nearest'});","document.getElementById('sixDetail3272')?.scrollIntoView({block:'start'});")
rep(" h+=sixDetail3272();\n groups.forEach", " h=sixDetail3272()+h;\n groups.forEach")
css=r"""
/* Compact tree applies only to the six-generation top fusion screen. */
#sixDetail3272{box-sizing:border-box;min-width:0;max-width:100%;scroll-margin-top:12px}
#sixDetail3272 .sixCompactHead3302{display:flex;justify-content:space-between;align-items:center;gap:8px}
#sixDetail3272 .sixCompactHead3302 b{overflow-wrap:anywhere}
#sixDetail3272 .sixCompactHead3302 button{min-height:36px;padding:4px 10px}
#sixDetail3272 .sixCompactChoice3302{display:block;margin:4px 0}
#sixDetail3272 .sixCompactChoice3302 select{width:100%;min-width:0;max-width:100%;min-height:38px;font-size:16px}
#sixDetail3272 .sixCompact3302{min-width:0;max-width:100%;padding:4px 0;overflow-wrap:anywhere}
#sixDetail3272 .sixCompactRoot3302,#sixDetail3272 .sixCompactChild3302{display:flex;flex-direction:column;align-items:center;min-width:0;gap:3px}
#sixDetail3272 .sixCompactRole3302{font-size:11px;line-height:14px;font-weight:700;color:#a5d5fa}
#sixDetail3272 .sixCompactRoot3302>.sixCompactRole3302{color:#ffd274}
#sixDetail3272 .sixCompactCard3302{box-sizing:border-box;display:flex;flex-direction:column;align-items:center;width:100%;max-width:88px;min-width:0;gap:3px;padding:4px;border:2px solid #ef9e9b;border-radius:9px;background:#17263b;text-align:center}
#sixDetail3272 .sixCompactRoot3302 .sixCompactCard3302{max-width:100px;box-shadow:0 0 0 2px #d8ad59}
#sixDetail3272 .sixCompactCard3302[data-kind=held]{border-color:#87dfa2}
#sixDetail3272 .sixCompactCard3302[data-kind=ready]{border-color:#77d3ff}
#sixDetail3272 .sixCompactCard3302[data-kind=conditional]{border-color:#ffd078;border-style:dashed}
#sixDetail3272 .sixCompactCard3302 .art{display:flex!important;width:100%!important;min-width:0!important;max-width:none!important;height:auto!important;min-height:0!important;max-height:none!important;aspect-ratio:1;margin:0!important;padding:0!important;flex:none!important}
#sixDetail3272 .sixCompactCard3302 .art img{width:100%!important;height:100%!important;max-width:none!important;max-height:none!important;object-fit:contain}
#sixDetail3272 .sixCompactCard3302 b{font-size:11px;line-height:1.2;overflow-wrap:anywhere;min-width:0}
#sixDetail3272 .sixCompactState3302{display:flex;align-items:center;justify-content:center;gap:3px;flex-wrap:wrap;font-size:10px;line-height:1.25}
#sixDetail3272 .sixCompactState3302 .it3242check,#sixDetail3272 .sixCompactState3302 .it3242cross{font-size:12px;min-width:18px;width:18px;height:18px;line-height:16px}
#sixDetail3272 .sixCompactSkill3302{color:#efc36c}
#sixDetail3272 .sixCompactFork3302{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:4px;position:relative;padding-top:15px;min-width:0}
#sixDetail3272 .sixCompactFork3302::before{content:"";position:absolute;top:5px;left:var(--edge);right:var(--edge);border-top:2px solid #91bfe8}
#sixDetail3272 .sixCompactFork3302::after{content:"";position:absolute;top:0;left:50%;height:5px;border-left:2px solid #91bfe8}
#sixDetail3272 .sixCompactChild3302{position:relative}
#sixDetail3272 .sixCompactChild3302::before{content:"";position:absolute;top:-10px;left:50%;height:8px;border-left:2px solid #91bfe8}
#sixDetail3272 .sixCompactToggle3302{min-height:34px;min-width:42px;padding:2px 8px;font-size:19px;line-height:1}
#sixDetail3272 .sixCompactToggle3302[aria-expanded=true]{border-color:#77d3ff;background:#214962}
#sixDetail3272 .sixCompactContinuation3302{position:relative;padding-top:10px}
#sixDetail3272 .sixCompactLine3302{position:absolute;left:var(--anchor);top:0;height:8px;border-left:2px solid #91bfe8}
#sixDetail3272 .sixCompactCaption3302{text-align:center;font-weight:700;font-size:11px;color:#a5d5fa}
#sixDetail3272 .sixCompactActions3302{margin-top:4px}
#sixDetail3272 .sixCompactInfo3302{margin-top:6px}
"""
s=s.replace("</style>",css+"</style>",1)
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if script.strip():
            js=Path(d)/("%d.js"%i);js.write_text(script,encoding="utf-8")
            subprocess.run(["node","--check",str(js)],check=True)
p.write_text(s,encoding="utf-8")
print("3.22.102 compact fusion tree patch applied; syntax OK.")
