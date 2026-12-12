'use strict';
// Synthetic catalog-driven cases. No private inventory or backup files.
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const {chromium,webkit}=require('playwright');
(async()=>{
  const engine=process.env.ENGINE;
  if(!['chromium','webkit'].includes(engine))throw Error('Invalid engine');
  const browser=await ({chromium,webkit}[engine]).launch();
  try{
    const ctx=await browser.newContext({viewport:{width:390,height:844}});
    await ctx.route('**/*',r=>/^(file:|data:|blob:)/.test(r.request().url())?r.continue():r.abort());
    const page=await ctx.newPage(),errors=[];
    page.on('pageerror',e=>errors.push(e.name));
    await page.goto(pathToFileURL(path.resolve('index.html')).href);
    const checks=await page.evaluate(async()=>{
      const out={},catalog=sixCatalog3272();
      const leaf=id=>[id,false,'',0,[]];
      let fixture;
      for(const [id,rules] of Object.entries(catalog.special)){
        if(!M[id]||M[id].r==='X')continue;
        const pairs=rules.filter(([a,b,p,r])=>M[a]&&M[b]&&a!==b&&a!==id&&b!==id&&!p&&!r);
        for(const [a,b] of pairs){
          const second=pairs.find(([c,d])=>![a,b].includes(c)&&![a,b].includes(d));
          if(!second)continue;
          const [c,d]=second,stock={[a]:3,[b]:3,[c]:3,[d]:3};
          const nodes=[[a,b],[c,d]].map(ps=>it3297Unpack([id,false,'',0,ps.map(leaf)],stock));
          if(nodes.every(n=>it3297Valid(n,id,stock))){fixture={id,a,b,c,d,stock,nodes};break;}
        }
        if(fixture)break;
      }
      if(!fixture)throw Error('No independent valid pair fixture');
      const {id,a,b,c,d,stock,nodes}=fixture;
      const next=fresh();
      Object.assign(next,{stock,goals:{},reserve:{},individuals:[],history:[],roadStage30:6});
      if(!replaceState20(next))throw Error('Synthetic setup rejected');
      const before=JSON.stringify(state),stored=localStorage.getItem(STORAGE);
      it3297Forget(id);
      const rows=nodes.map(n=>({id,n,reason:'QA'})),sig=r=>r.map(x=>[x.slot,x.n.key]);
      const first=it3297Slots(id,stock,rows);
      out.twoDistinct=first.length===2&&new Set(first.map(x=>x.n.key)).size===2;
      out.stableOrder=JSON.stringify(sig(it3297Slots(id,stock,rows.slice().reverse())))===JSON.stringify(sig(first));
      it3297Memory.clear();
      out.persistedOrder=JSON.stringify(sig(it3297Slots(id,stock,rows.slice().reverse())))===JSON.stringify(sig(first));
      const reduced={...stock,[a]:0};
      const after=it3297Slots(id,reduced,rows);
      out.invalidRemoved=!after.some(x=>x.n.key===nodes[0].key);
      out.survivorSlot=after.some(x=>x.n.key===nodes[1].key&&x.slot===first[1].slot);
      out.quantities=auditRoute3287(it3297Unpack([id,false,'',0,[leaf(a),leaf(a)]],{[a]:1}),{[a]:1}).missing===1;
      out.immediate=nodes.every(recommendIsImmediate3334)&&!recommendIsImmediate3334({...nodes[0],conditional:true})&&!recommendIsImmediate3334({...nodes[0],depth:2});
      const low=Object.keys(M).find(k=>M[k].r==='G'),high=Object.keys(M).find(k=>M[k].r==='S');
      out.lowMaterial=routeRankCompare3289({need:{[low]:2}},{need:{[high]:1}})<0;
      out.highOutput= recommendDisplayCompare3333({id:high,n:nodes[0]},{id:low,n:nodes[1]},'collection')<0;
      const p=calculate(state.mode,state.goals,state.stock,state.reserve),snap=sixSnapshot3272();
      const recommendations=recommendRows3331('collection',state,p,snap,null,state.reserve,true);
      out.collectionHasTarget=recommendations.some(r=>r.id===id);
      out.collectionRank=recommendations.every((r,i)=>!i||RANKS.indexOf(M[recommendations[i-1].id].r)>=RANKS.indexOf(M[r.id].r));
      out.collectionValid=recommendations.every(r=>recommendIsImmediate3334(r.n)&&it3297Valid(r.n,r.id,snap.stock)&&!get(state.stock,r.id));
      const client=createSixClient3272(sixWorker3272);
      try{
        const input={...catalog,stock:snap.stock,stage:snap.stage,catalogRevision:SIX_REV3272};
        const result=await client.request(input);
        const direct=result.reach.get(id);
        out.workerDirect=!!direct&&direct.min===1;
        out.workerDepth=[...result.reach.values()].every(v=>Number.isInteger(v.min)&&v.min>=1&&v.min<=6);
        const witness=direct?.minWitness;
        out.workerWitness=!!witness&&auditRoute3287(witness,snap.stock).valid&&auditRoute3287(witness,snap.stock).missing===0;
        out.workerCache=(await client.request(input))===result;
        out.workerInvalidation=(await client.request({...input,stock:{}})).reach.size===0;
      }finally{client.clear();}
      out.previewPreservesState=JSON.stringify(state)===before&&localStorage.getItem(STORAGE)===stored;
      return out;
    });
    for(const [name,ok] of Object.entries(checks)){assert.equal(ok,true,name);console.log('PASS '+engine+' '+name);}
    assert.deepEqual(errors,[]);console.log('PASS '+engine+' no page errors');
    await ctx.close();
  }finally{await browser.close();}
})().catch(e=>{console.error('Search QA failed: '+e.name+' '+String(e.message).split('\n')[0].slice(0,160));process.exitCode=1;});
