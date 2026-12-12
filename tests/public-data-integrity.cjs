'use strict';
// Independently authored public QA: synthetic scenarios only. No private inventory.
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const {chromium,webkit}=require('playwright');
(async()=>{
  const engine=process.env.ENGINE;
  if(!['chromium','webkit'].includes(engine))throw Error('Invalid engine');
  const browser=await ({chromium,webkit}[engine]).launch();
  try {
    const ctx=await browser.newContext({viewport:{width:390,height:844}});
    await ctx.route('**/*',r=>/^(file:|data:|blob:)/.test(r.request().url())?r.continue():r.abort());
    const page=await ctx.newPage(),errors=[];
    page.on('pageerror',e=>errors.push(e.name));
    await page.goto(pathToFileURL(path.resolve('index.html')).href);
    const outcomes=await page.evaluate(()=>{
      const out={};
      const [a,b,c]=Object.keys(M).slice(0,3);
      const person=(uid,species)=>cleanIndividual({uid,species});
      const parent=person('iQaParent',a),child=person('iQaChild',a);
      const row={id:a,before:{[a]:3,[b]:2},after:{[a]:3,[b]:1},individualsBefore:[parent],individualsAfter:[child],at:'2026-01-01T00:00:00.000Z'};
      out.retention=cleanHistory20([row],[]).length===1;
      const same={...row,before:{[a]:2},after:{[a]:1}};
      out.sameSpecies=cleanHistory20([same],[]).length===1;
      out.badQuantity=cleanHistory20([{...same,before:{[a]:1},after:{[a]:0},individualsAfter:[]}],[]).length===0;
      const wrong=person('iQaWrong',b);
      out.badChild=cleanHistory20([{...row,individualsAfter:[wrong]}],[]).length===0;
      const s=fresh();Object.assign(s,{stock:{[a]:3,[b]:1},goals:{},reserve:{},individuals:[child],history:sealHistory3228([row]),fusionLog3300:[fusionLogRow3300(row)]});
      const loaded=validateBackup20(JSON.parse(packState3227(s,true))).data;
      out.roundTrip=loaded.history.length===1&&get(loaded.stock,a)===3&&get(loaded.stock,b)===1&&loaded.individuals.length===1;
      const undo=fusionUndoNext3274(loaded);
      out.undo=!!undo&&get(undo.stock,a)===3&&get(undo.stock,b)===2&&undo.individuals[0]?.uid===parent.uid;
      out.protected=realFusionLedger3263({...s,reserve:{[b]:1}},[a,b],a).some(r=>r.id===b&&!r.ok);
      out.missing=realFusionLedger3263({...s,stock:{[a]:3,[b]:0}},[a,b],a).some(r=>r.id===b&&!r.ok);
      const q=recommendCounts3332(a,{stock:{[a]:11},goals:{[a]:2}},{demand:{[a]:14},need:{[a]:5}},{[a]:6});
      out.counts=q.owned===11&&q.required===14&&q.missing===5&&q.protectedExtra===4;
      out.ordinaryHistory=cleanHistory20([{id:c,before:{[a]:1,[b]:1,[c]:0},after:{[a]:0,[b]:0,[c]:1},at:row.at}],[]).length===1;
      localStorage.setItem(STORAGE,packState3227(loaded));
      return out;
    });
    for(const [name,ok] of Object.entries(outcomes)){assert.equal(ok,true,name);console.log('PASS '+engine+' '+name);}
    await page.reload();
    assert.equal(await page.evaluate(()=>state.history.length===1&&state.individuals.length===1&&state.individuals[0].uid==='iQaChild'),true,'reload');
    assert.deepEqual(errors,[]);console.log('PASS '+engine+' reload and no page errors');
    await ctx.close();
  }finally{await browser.close();}
})().catch(e=>{console.error('Extended QA failed: '+e.name+' '+String(e.message).split('\n')[0].slice(0,160));process.exitCode=1;});
