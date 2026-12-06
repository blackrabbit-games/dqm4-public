'use strict';
// Synthetic regression suite; no actual browser data. Run: node tests/regression.cjs
function runRegression(html){
 const match=html.match(/<script[^>]*>([\s\S]*?)<\/script>/);
 if(!match||!/\brender\(\);\s*$/.test(match[1]))throw Error("Application script not found");
 const code=match[1].replace(/render\(\);\s*$/,"");
 const checks=String.raw`
 return (()=> {
 const results=[];
 const check=(name,ok,details=null)=>results.push({name,ok:!!ok,...(details===null?{}:{details})});
 const ids=Object.keys(M),roots=ROOTS.filter(id=>DEFAULT[id]>0);
 check('catalog 573',ids.length===573);
 check('goal quantity 29',sum(DEFAULT)===29);
 recompute();
 check('initial 3477 steps',sum(plan.leaves)+sum(plan.fusions)===3477,[sum(plan.leaves),sum(plan.fusions)]);
 const fixture=fresh();
 fixture.stock=Object.fromEntries(ids.map(id=>[id,roots.includes(id)?0:5]));
 fixture.individuals=[];
 for(const id of ids)if(fixture.stock[id])for(let n=0;n<4&&fixture.individuals.length<2000;n++){
  fixture.individuals.push(cleanIndividual({uid:'itest'+fixture.individuals.length,species:id,nick:'test'+fixture.individuals.length,lock:n===0,skills:[{name:n===0?'REGRESSION-SKILL':'',sp:0}]}));
 }
 let remain=2856-sum(fixture.stock);
 for(const id of ids)if(remain>0&&!roots.includes(id)){fixture.stock[id]++;remain--;}
 state=validateBackup20(fixture).data;
 check('fixture stock 2856',sum(state.stock)===2856);
 check('fixture ledger 2000',state.individuals.length===2000);
 check('fixture none of 29 goals acquired',roots.every(id=>get(state.stock,id)===0));
 check('fixture 500 locked',state.individuals.filter(x=>x.lock).length===500);
 const digest=p=>JSON.stringify([p.leaves,p.fusions,p.demand,p.gap,p.blocked]);
 for(let stage=0;stage<7;stage++)for(const mode of ['s','g','a']){
  state.mode=mode;state.roadStage30=stage;state.regionLimit=Math.min(5,stage);calcCache3170=null;recompute();
  const normal=digest(plan),reserve=JSON.stringify(effectiveReserve()),counts=[sum(plan.leaves),sum(plan.fusions)];
  calcCache3170=null;indexedRender3224(()=>recompute());
  check('plan stage '+stage+' mode '+mode,normal===digest(plan)&&reserve===JSON.stringify(effectiveReserve())&&counts[0]+counts[1]>0,counts);
 }
 state.mode='a';state.roadStage30=4;state.regionLimit=4;
 for(const [id,name] of NAV){
  tab=id;
  try{render();const h=document.getElementById('main').innerHTML;
   const used=[...h.matchAll(/\sid="([^"]+)"/g)].map(x=>x[1]);
   check('screen '+id,h.length>0&&!h.includes('[object Object]')&&new Set(used).size===used.length,h.length);
  }catch(e){check('screen '+id,false,String(e));}
 }
 tab='individual';individualSearch='';individualFilter='all';ledgerPage3224=0;
 const rows=ledgerRows3224(),all=[];
 for(let p=0;p<100;p++)all.push(...ledgerData3224(p,rows).rows.map(x=>x.uid));
 check('ledger 100 pages no duplicate or loss',all.length===2000&&new Set(all).size===2000&&all.every((id,i)=>id===rows[i].uid));
 check('ledger last page clamp',ledgerData3224(200).p===99&&ledgerData3224(-1).p===0);
 check('ledger search and lock filters',ledgerRows3224('REGRESSION-SKILL','lock').length===500&&ledgerRows3224('no-match-12345').length===0&&ledgerRows3224('','goal').length===0);
 ledgerPage3224=70;let view=viewState3197();ledgerPage3224=0;restoreView3197(view);
 check('ledger view restoration',ledgerPage3224===70);
 const locked=state.individuals.find(x=>x.lock);const id=locked.species,before=get(effectiveReserve(),id);
 locked.lock=false;const after=indexedRender3224(()=>get(effectiveReserve(),id));locked.lock=true;
 check('lock change across render scopes',after===before-1&&indexedRender3224(()=>get(effectiveReserve(),id))===before);
 check('save mock storage',save()===true);
 const packed=localStorage.getItem(STORAGE);
 const restored=validateBackup20(JSON.parse(packed)).data;
 check('save round trip',JSON.stringify(restored.stock)===JSON.stringify(state.stock)&&JSON.stringify(restored.individuals)===JSON.stringify(state.individuals)&&JSON.stringify(restored.goals)===JSON.stringify(state.goals));
 const external=JSON.stringify({...state,stock:{...state.stock,[id]:get(state.stock,id)+1}});
 localStorage.setItem(STORAGE,external);
 check('concurrent save protection',save()===false&&localStorage.getItem(STORAGE)===external);
 localStorage.setItem(STORAGE,packed);
 check('invalid data rejected',(()=>{try{validateBackup20({...state,individuals:[state.individuals[0],state.individuals[0]]});return false;}catch(e){return true;}})());
 return results;
 })();`;
 const el=()=>({innerHTML:"",value:"",textContent:"",open:false,remove(){},close(){this.open=false},showModal(){this.open=true},insertAdjacentHTML(){},scrollIntoView(){},append(){},appendChild(){},classList:{add(){},remove(){},toggle(){},contains(){return false}},style:{},querySelectorAll:()=>[],querySelector:()=>el(),addEventListener(){},setAttribute(){},removeAttribute(){},dataset:{},focus(){}});
 const elements=new Map();
 const document={getElementById(id){if(!elements.has(id))elements.set(id,el());return elements.get(id)},querySelector:()=>el(),querySelectorAll:()=>[],createElement:()=>el(),addEventListener(){},body:el(),documentElement:el()};
 const mem=new Map(),storage={getItem:k=>mem.get(k)??null,setItem:(k,v)=>mem.set(k,v),removeItem:k=>mem.delete(k)};
 const window={addEventListener(){},scrollTo(){},location:{},matchMedia:()=>({matches:false})};
 return new Function("window","document","localStorage","sessionStorage","location","navigator","history","requestAnimationFrame","setTimeout","clearTimeout","scrollY","CSS",code+"\n"+checks)(window,document,storage,storage,{},{},{},()=>0,()=>0,()=>{},0,{escape:s=>s});
}
const fs=require('node:fs'),path=require('node:path');
const result=runRegression(fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8'));
for(const c of result)console.log((c.ok?'PASS ':'FAIL ')+c.name+(c.details===undefined?'':' '+JSON.stringify(c.details)));
console.log(result.filter(c=>c.ok).length+'/'+result.length+' passed');
process.exitCode=result.some(c=>!c.ok)?1:0;
