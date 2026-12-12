'use strict';
// Synthetic family and strengthening cases; no personal inventory.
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
  const checks=await page.evaluate(()=>{
   const out={},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
   const p=['スライム','ドラゴン'],g=['自然','魔獣','物質','悪魔'],empty=Array(4).fill('なし');
   const calc=familyBreakdown3339(p,g,50,'B');
   out.parentPoints=eq(calc.rows.map(r=>r.parent),[4,2,2,0,2,2]);
   out.grandPoints=eq(calc.rows.map(r=>r.grand),[0,2,2,4,2,2]);
   out.diversity=calc.diverse&&calc.rows.every(r=>r.extra===2);
   out.percent=eq(calc.rows.map(r=>r.percent),[6,6,6,6,6,6]);
   out.noGrand=familyBreakdown3339(p,empty,50,'B').rows.every(r=>r.grand===0&&r.extra===0);
   out.repeatedGrand=!familyBreakdown3339(p,Array(4).fill('自然'),50,'B').diverse;
   out.zero=familyBreakdown3339(p,g,0,'B').rows.every(r=>r.percent===0);
   out.invalid=familyBreakdown3339(p,g,51,'B')===null&&familyBreakdown3339(p,g,-1,'B')===null&&familyBreakdown3339(p,g,2.5,'B')===null&&familyBreakdown3339(['invalid','自然'],g,3,'G')===null;
   out.caps=Object.entries({G:3,F:5,E:10,D:20,C:35,B:50,A:70,S:85,X:100}).every(([rank,cap])=>familyBreakdown3339(p,g,cap,rank)?.cap===cap&&familyBreakdown3339(p,g,cap+1,rank)===null);
   const ids=Object.keys(M),target=ids.find(i=>M[i].r==='G'&&family15(i)==='スライム'),donors=FAMILY15.map(f=>ids.find(i=>i!==target&&'GFEDC'.includes(M[i].r)&&family15(i)===f)).filter(Boolean);
   const rare=ids.find(i=>M[i].r==='S');
   const s=fresh();Object.assign(s,{stock:Object.fromEntries([[target,1],...donors.map(i=>[i,4]),[rare,4]]),goals:{},reserve:{},individuals:[],history:[]});
   if(!replaceState20(s))throw Error('Fixture rejected');
   const before=JSON.stringify(state),stored=localStorage.getItem(STORAGE),plus=capFor15(target),planFixture={demand:{}};
   const roles=['attack','spell','tank','heal','support'];
   const scores={attack:[2],spell:[5,1],tank:[0,3],heal:[1,5],support:[4,1]};
   for(const role of roles){
    const rows=strengthRows3340(target,role,state,planFixture,plus);
    const value=r=>{const ix=scores[role];return [(['spell','support'].includes(role)?r.bonus.rows[ix[0]].points:0),ix.reduce((n,i)=>n+r.bonus.rows[i].points,0)];};
    out['purpose_'+role]=rows.length>0&&rows.every((r,i)=>{if(!i)return true;const a=value(rows[i-1]),b=value(r);return a[0]>b[0]||(a[0]===b[0]&&a[1]>=b[1]);});
   }
   const normal=strengthRows3340(target,'attack',state,planFixture,plus),all=strengthRows3340(target,'attack',state,planFixture,plus,true);
   out.rareDefault=!normal.some(r=>r.donor===rare)&&normal.every(r=>'GFEDC'.includes(M[r.donor].r));
   out.rareOptIn=all.some(r=>r.donor===rare);
   const donor=normal[0]?.donor;if(!donor)throw Error('No strengthening donor');
   out.keepOne=normal.every(r=>r.keep>=1&&r.surplus===get(state.stock,r.donor)-r.keep);
   out.reserveBlocked=!strengthRows3340(target,'attack',{...state,reserve:{[donor]:4}},planFixture,plus).some(r=>r.donor===donor);
   out.demandBlocked=!strengthRows3340(target,'attack',state,{demand:{[donor]:4}},plus).some(r=>r.donor===donor);
   const locked=Array.from({length:4},(_,i)=>cleanIndividual({uid:'iQaLocked'+i,species:donor,lock:true}));
   out.lockedBlocked=!strengthRows3340(target,'attack',{...state,individuals:locked},planFixture,plus).some(r=>r.donor===donor);
   out.invalidPlus=strengthRows3340(target,'attack',state,planFixture,plus+1).length===0;
   out.retentionPair=normal.every(r=>r.pair.parents.includes(target)&&r.pair.parents.includes(r.donor));
   out.entry=strengthEntry3341(target,1,'tree').includes('data-strength-target3341="'+target+'"')&&!strengthEntry3341(ids.find(i=>!get(state.stock,i)),1,'tree');
   out.previewPreservesState=JSON.stringify(state)===before&&localStorage.getItem(STORAGE)===stored;
   return out;
  });
  for(const [name,ok] of Object.entries(checks)){assert.equal(ok,true,name);console.log('PASS '+engine+' '+name);}
  assert.deepEqual(errors,[]);console.log('PASS '+engine+' no page errors');
  await ctx.close();
 }finally{await browser.close();}
})().catch(e=>{console.error('Growth QA failed: '+e.name+' '+String(e.message).split('\n')[0].slice(0,160));process.exitCode=1;});
