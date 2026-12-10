from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('Ver.3.22.111</title>','Ver.3.22.112</title>')
rep("const VERSION3280='3.22.111';","const VERSION3280='3.22.112';")
rep('<button type="button" data-best-build3311 onclick="openBestBuild3311()">最強モンスター育成</button>','<button type="button" data-best-build3311 onclick="openBestBuild3311()">最強モンスター育成</button><button type="button" data-skill-lookup3312 onclick="openSkillLookup3312()">スキル逆引き・継承</button>')
rep('\nload20();\nwindow.PlannerTest=',r"""
/* Read-only skill lookup: distinguish species candidates from recorded skills. */
const skillPopular3312=['攻撃力アップ4','かしこさアップ4','すばやさアップ4','HPアップ4','守備力アップ4','MPアップ4','超回復SP','剣闘士','光の極意','ストーム','インテリ'];
function skillCatalog3312(s=state){
 return [...new Set([...Object.values(M).flatMap(m=>m.sk||[]),...(s.individuals||[]).flatMap(x=>(x.skills||[]).map(v=>v.name)),...Object.keys(PROOF18),...STAT_SKILLS.flatMap(n=>[1,2,3,4].map(i=>n+'アップ'+i)),...skillPopular3312].filter(x=>typeof x==='string'&&x.trim()))].sort((a,b)=>a.localeCompare(b,'ja',{numeric:true}));
}
function skillRows3312(names,s=state){
 const wanted=new Set(names),by=new Map(),tracked=new Map();
 for(const x of s.individuals||[]){
  if(!M[x.species])continue;
  tracked.set(x.species,(tracked.get(x.species)||0)+1);
  const matches=(x.skills||[]).filter(v=>wanted.has(v.name));
  if(matches.length){if(!by.has(x.species))by.set(x.species,[]);by.get(x.species).push({uid:x.uid,nick:x.nick,lv:x.lv,protected:!!(x.lock||x.goal),skills:matches});}
 }
 return Object.keys(M).filter(id=>M[id].sk.some(n=>wanted.has(n))||by.has(id)).map(id=>{
  const records=by.get(id)||[],native=M[id].sk.filter(n=>wanted.has(n)),owned=get(s.stock,id),unknown=Math.max(0,owned-(tracked.get(id)||0));
  return {id,records,native,owned,unknown,loc:allLoc(M[id]),usable:records.filter(x=>!x.protected).length};
 }).sort((a,b)=>b.usable-a.usable||b.records.length-a.records.length||Number(b.unknown>0&&b.native.length>0)-Number(a.unknown>0&&a.native.length>0)||Number(b.loc.length>0)-Number(a.loc.length>0)||RANKS.indexOf(M[a.id].r)-RANKS.indexOf(M[b.id].r)||Number(a.id)-Number(b.id));
}
let skillQuery3312='',skillSelected3312='攻撃力アップ4',skillOwned3312='all',skillLimit3312=20;
function skillSelect3312(v){skillSelected3312=v;skillLimit3312=20;skillPaint3312();}
function skillSearch3312(v){
 skillQuery3312=v;
 const opts=skillCatalog3312().filter(n=>normalize30(n).includes(normalize30(v)));
 if(opts.length&&!opts.includes(skillSelected3312))skillSelected3312=opts[0];
 skillLimit3312=20;skillPaint3312();
}
function skillRowHTML3312(r){
 const records=r.records.map(x=>'<small class="'+(x.protected?'warn':'ok')+'">'+esc(x.nick||('個体 '+x.uid.slice(-8)))+'／Lv'+esc(x.lv||'?')+(x.protected?'／保護':'')+'：'+x.skills.map(v=>esc(v.name)+' '+esc(v.sp===''||v.sp==null?'?':v.sp)+'SP').join('・')+'</small>').join('');
 return '<div class="row skillDonor3312">'+art(r.id)+'<div class="grow"><b>'+esc(M[r.id].n)+'</b><small>'+esc(M[r.id].r)+'ランク／所持 '+r.owned+'体／記録確認 '+r.records.length+'体</small>'+(r.native.length?'<small>種族候補：'+esc(r.native.join('・'))+'</small>':'')+(r.native.length&&r.unknown?'<small>未登録 '+r.unknown+'体（スキル要確認）</small>':'')+records+(r.loc.length?'<small>'+esc(r.loc.join(' ／ '))+'</small>':'<small>直接入手：図鑑記録なし</small>')+'</div></div>';
}
function skillPaint3312(){
 const host=document.getElementById('skillRows3312'),select=document.getElementById('skillSelect3312');if(!host||!select)return;
 const opts=skillCatalog3312().filter(n=>normalize30(n).includes(normalize30(skillQuery3312)));
 select.innerHTML=opts.map(n=>'<option'+(n===skillSelected3312?' selected':'')+'>'+esc(n)+'</option>').join('');
 if(!opts.length){host.innerHTML='<p>該当スキルなし</p>';return;}
 const name=skillSelected3312=select.value,spec=skillSpec(name,''),direct=skillRows3312([name]);
 const include=r=>skillOwned3312==='all'||(skillOwned3312==='owned'?r.owned>0:r.records.length>0);
 const renderRows=rows=>{const rr=rows.filter(include);return '<small>'+rr.length+'種</small>'+rr.slice(0,skillLimit3312).map(skillRowHTML3312).join('')+(rr.length?'':'<p>該当なし</p>');};
 const groups=(spec.groups||[]).filter(g=>g.length>1||g[0]!==name);
 const hasMore=[direct,...groups.map(g=>skillRows3312(g))].some(rs=>rs.filter(include).length>skillLimit3312);
 const proof=proofEvidence18(name);
 host.innerHTML='<article class="panel"><h3>'+esc(name)+'</h3>'+(spec.steps?.length?'<h4>進化・継承条件</h4><ol>'+spec.steps.map(x=>'<li>'+esc(x.from)+'：'+esc(x.sp)+'SP → '+esc(x.to)+'</li>').join('')+'</ol>':'')+(spec.finalSP?'<small>育成目安：'+esc(spec.finalSP)+'SP</small>':'')+(spec.desc?'<small>'+esc(spec.desc)+'</small>':'')+(proof?'<small>証：'+get(p18().stock,name)+'個（'+(proof===2?'入手可否要確認':'収録候補')+'）</small>':'')+'</article><article class="panel"><h3>直接所持・習得候補</h3>'+renderRows(direct)+'</article>'+groups.map(g=>'<article class="panel"><h3>起点素材：'+esc(g.join('／'))+'</h3>'+renderRows(skillRows3312(g))+'</article>').join('')+(hasMore?'<button type="button" onclick="skillLimit3312+=20;skillPaint3312()">さらに20件</button>':'');
}
function openSkillLookup3312(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 skillQuery3312='';skillSelected3312='攻撃力アップ4';skillOwned3312='all';skillLimit3312=20;
 body.innerHTML='<section class="metalGuide3304 skillLookup3312"><button type="button" onclick="openMenu20()">‹ その他</button><h2>スキル逆引き・継承</h2><input type="search" aria-label="スキル名検索" placeholder="スキル名" oninput="skillSearch3312(this.value)"><select id="skillSelect3312" aria-label="スキル選択" onchange="skillSelect3312(this.value)"></select><select aria-label="所持条件" onchange="skillOwned3312=this.value;skillLimit3312=20;skillPaint3312()"><option value="all">全候補</option><option value="owned">所持種族のみ</option><option value="confirmed">個体記録確認済み</option></select><small>種族候補と個体記録は別。保護個体は消費しない。親Lv10以上。</small><div id="skillRows3312"></div></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;skillPaint3312();return true;
}
load20();
window.PlannerTest=""")
s=s.replace('</style>','.skillLookup3312 #skillRows3312{display:grid;gap:8px;min-width:0}.skillDonor3312{padding:6px 0;border-top:1px solid var(--line);align-items:flex-start}.skillDonor3312 .grow{min-width:0;overflow-wrap:anywhere}.skillDonor3312 small{display:block}.skillLookup3312 select,.skillLookup3312 input{max-width:100%;min-width:0;width:100%}</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.112 skill lookup; syntax OK')
