'use strict';
// Public catalog and independently constructed synthetic quantities only.
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const {chromium,webkit}=require('playwright');
(async()=>{
 const engine=process.env.ENGINE;
 if(!['chromium','webkit'].includes(engine))throw Error('Invalid engine');
 const browser=await ({chromium,webkit}[engine]).launch();
 try{
  const ctx=await browser.newContext({viewport:{width:390,height:844},hasTouch:true});
  await ctx.route('**/*',r=>/^(file:|data:|blob:)/.test(r.request().url())?r.continue():r.abort());
  const page=await ctx.newPage(),errors=[];
  page.on('pageerror',e=>errors.push(e.name));
  await page.goto(pathToFileURL(path.resolve('index.html')).href);
  const data=await page.evaluate(()=>{
   const checks={};
   const ids=Object.keys(M),root=ids.find(i=>M[i].n==='ゴールデンゴーレム');
   const groups=Array.from({length:6},(_,i)=>group3183(root+'~'+(i+1))).filter(Boolean);
   const find=names=>groups.find(g=>g.parents.map(p=>M[p].n).sort().join('|')===names.slice().sort().join('|'));
   const group=find(['ゴーレム','シーゴーレム']),other=find(['ようがんまじん','ひょうがまじん']);
   if(!group||!other)throw Error('Catalog fixture unavailable');
   const id=group.id,[a,b]=group.parents,actual=ids.find(i=>M[i].n==='ゴーレム');
   checks.examples=groupDisplay3345(id).name==='ゴーレム'&&groupDisplay3345(other.id).name==='こうてつまじん'&&groupDisplay3345(id).note==='作成例';
   const unknown=groups.find(g=>g.id!==id&&g.id!==other.id&&!groupDisplay3345(g.id).artId);
   checks.noFabricatedArt=!!unknown&&!it3291Card(unknown.id,'ready','QA').includes('<img');
   const s=fresh();
   Object.assign(s,{stock:{[a]:4,[b]:2},goals:{},reserve:{},individuals:[],history:[]});
   if(!replaceState20(s))throw Error('Fixture rejected');
   const initial=JSON.stringify(state);
   const n={id,children:[a,b].map(p=>({id:p,children:[],depth:0,conditional:false})),depth:1,conditional:true};
   const panel=document.createElement('div');panel.innerHTML=it3291Route(n);
   const button=panel.querySelector('[data-route-register3278="'+id+'"]');
   checks.button=!!button&&button.textContent==='配合登録'&&button.previousElementSibling?.classList.contains('it3291fork');
   checks.noInternalNames=!panel.textContent.includes('祖父母組')&&!panel.textContent.includes('4体配合');
   checks.dialog=routeRegister3278(id,[b,a].join(','))&&!!document.getElementById('realActual3263');
   document.getElementById('realFusion3263').close();
   checks.actualRequired=realFusionNext3263(state,id,[a,b],['',''],{uid:'iQaLineage'})===null;
   const wrong=ids.find(k=>k!==a&&k!==b);
   checks.wrongPair=realFusionNext3263(state,id,[a,wrong],['',''],{actual,uid:'iQaLineage'})===null;
   const protectedState={...state,reserve:{[b]:2}};
   checks.protection=realFusionNext3263(protectedState,id,[a,b],['',''],{actual,uid:'iQaLineage'})===null;
   const missingState={...state,stock:{[a]:4,[b]:0}};
   checks.missing=realFusionNext3263(missingState,id,[a,b],['',''],{actual,uid:'iQaLineage'})===null;
   const next=realFusionNext3263(state,id,[a,b],['',''],{actual,uid:'iQaLineage'});
   if(!next)throw Error('Valid transaction rejected');
   checks.exactDelta=get(next.stock,a)===3&&get(next.stock,b)===1&&get(next.stock,id)===1;
   checks.lineage=next.individuals.length===1&&lineageValid3183(next.individuals[0])&&next.individuals[0].lineage3183.actual===actual;
   checks.history=next.history.length===1&&JSON.stringify(state)===initial;
   if(!replaceState20(next))throw Error('Transaction save rejected');
   checks.actualName=groupDisplay3345(id,true).name===M[actual].n&&groupDisplay3345(id,true).note==='';
   const saved=state;state={...saved,individuals:[]};
   checks.unregistered=groupDisplay3345(id,true).note==='実種族未登録'&&!groupDisplay3345(id,true).artId;
   state=saved;
   const restored=validateBackup20(JSON.parse(packState3227(state,true))).data;
   checks.backup=restored.history.length===1&&lineageValid3183(restored.individuals[0]);
   const undo=fusionUndoNext3274(restored);
   checks.undo=!!undo&&get(undo.stock,a)===4&&get(undo.stock,b)===2&&get(undo.stock,id)===0&&undo.individuals.length===0;
   return {checks,id,a,b,actual};
  });
  for(const [name,ok] of Object.entries(data.checks)){assert.equal(ok,true,name);console.log('PASS '+engine+' '+name);}
  await page.reload();
  const reloaded=await page.evaluate(({id,a,b,actual})=>get(state.stock,id)===1&&get(state.stock,a)===3&&get(state.stock,b)===1&&state.history.length===1&&state.individuals.some(x=>x.species===id&&lineageValid3183(x)&&x.lineage3183.actual===actual),data);
  assert.equal(reloaded,true,'reload');assert.deepEqual(errors,[]);console.log('PASS '+engine+' reload and no page errors');
  await ctx.close();
 }finally{await browser.close();}
})().catch(e=>{console.error('Intermediate QA failed: '+e.name+' '+String(e.message).split('\n')[0].slice(0,160));process.exitCode=1;});
