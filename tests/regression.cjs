'use strict';
// Synthetic regression suite; no actual browser data. Includes lossless history and sequential transaction tests. Includes Ver.3.22.6 operation checks. Run: node tests/regression.cjs
function runRegression(html){
 const match=html.match(/<script[^>]*>([\s\S]*?)<\/script>/);
 const ending=/\brender\(\);\s*(?:versionInit3280\(\);\s*)?$/;
 if(!match||!ending.test(match[1]))throw Error("Application script not found");
 const code=match[1].replace(ending,"");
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

 state=fresh();state.stock={'64':4,'1':5};state.individuals=[cleanIndividual({uid:'ioperation1',species:'64',goal:'64',copy:4,lv:25,skills:[{name:'テスト',sp:10}]})];
 state.extraOrders=[{uid:'eoperation1',species:'1',qty:5,have:3,note:''}];state.gearStock15={'ゴールド':123};
 storageBaseline3170=localStorage.getItem(STORAGE);storageBlocked20=false;saveOK=true;tab='stock';calcCache3170=null;recompute();
 const snapshot=()=>JSON.stringify(state);
 for(const [label,val] of [['empty',''],['negative','-1'],['decimal','2.5'],['exponent','1e2'],['overflow','100000']]){
  const before=snapshot();const ok=editExtra('eoperation1','qty',val);check('extra invalid '+label,ok===false&&snapshot()===before);
 }
 {const before=snapshot();check('extra cannot reduce required below acquired',editExtra('eoperation1','qty','2')===false&&snapshot()===before);}
 {const before=snapshot();check('extra cannot exceed required',editExtra('eoperation1','have','6')===false&&snapshot()===before);}
 for(const [label,val] of [['empty',''],['negative','-1'],['decimal','1.5'],['exponent','1e2'],['overflow','100000000']]){
  const before=snapshot();check('gear invalid '+label,setGearStock15('ゴールド',val)===false&&snapshot()===before);
 }
 check('goal cannot orphan allocated copy',goalReserveNext3211(state,'goals','64','3')===null);
 check('goal can keep or increase allocated copies',!!goalReserveNext3211(state,'goals','64','4')&&!!goalReserveNext3211(state,'goals','64','5'));
 check('direct count does not truncate paste',!directCountHTML3200('1').includes('maxlength="5"'));
 const el=id=>document.getElementById(id);
 el('extraSpecies').value='1';el('extraQty').value='1.5';el('extraNote').value='';
 {const before=snapshot();check('add extra rejects fractional quantity',addExtra()===false&&snapshot()===before);}
 const orig=state.extraOrders;
 state.extraOrders=Array.from({length:500},(_,i)=>({uid:'ecap'+i,species:'1',qty:1,have:0,note:''}));el('extraQty').value='1';
 {const before=snapshot();check('extra cap prevents reload truncation',addExtra()===false&&snapshot()===before);}
 state.extraOrders=orig;
 const set=(id,v)=>el(id).value=v;
 set('iNick','');set('iLv','25');set('iPlus','');set('iSize','');set('iNature','');set('iGoal','64');set('iCopy','4');set('iNote','');
 for(let i=0;i<3;i++){set('iSkill'+i,i===0?'テスト':'');set('iSP'+i,i===0?'10':'');}
 for(const [field,value,reset] of [['iLv','101','25'],['iLv','1.5','25'],['iCopy','3.5','4'],['iSP0','-1','10'],['iSP0','3.5','10']]){
  set(field,value);const before=snapshot();check('individual rejects '+field+'='+value,saveIndividual('ioperation1')===false&&snapshot()===before);set(field,reset);
 }
 check('valid integer input',countInput3200('１２３')===123&&countInput3200('99999')===99999&&countInput3200('100000')===null);
 tab='individual';ledgerPage3224=0;individualSearch='operation';individualFilter='goal';roadStack30=[];render();
 const backView=viewState3197();setTab('stock');back30();
 check('back restores ledger search and filter',tab===backView.tab&&individualSearch==='operation'&&individualFilter==='goal');
 const d=el('detail');d.open=true;window.detailId='1';const ticket=beginFusion3223('1');
 {const before=snapshot();check('fusion rejects incorrect token',recordFusion13('1',ticket.token+1)===false&&snapshot()===before);}
 state.stock['1']++;{const before=snapshot();check('fusion rejects stale ticket',recordFusion13('1',ticket.token)===false&&fusionTicket3223===null&&snapshot()===before);}
 d.open=false;
 check('stock rejects count below ledger',stockAbsolute3200(state,'64','0')===null);
 check('stock accepts boundary 99999',stockAbsolute3200(state,'1','99999')?.stock['1']===99999);
 check('atlas rejects stale draft',atlasDraftNext3200(state,{'1':{raw:'8',before:0}})===null);
 check('atlas accepts current draft',atlasDraftNext3200(state,{'1':{raw:'8',before:get(state.stock,'1')}})?.stock['1']===8);
 check('extra valid edit persists',editExtra('eoperation1','have','4')===true&&state.extraOrders[0].have===4);
 check('extra valid quantity persists',editExtra('eoperation1','qty','６')===true&&state.extraOrders[0].qty===6);
 el('extraQty').value='2';check('extra valid addition persists',addExtra()===true&&state.extraOrders.length===2&&state.extraOrders[1].qty===2);
 check('gear upper boundary persists',setGearStock15('ゴールド','99999999')===true&&state.gearStock15['ゴールド']===99999999);
 check('gear zero persists',setGearStock15('ゴールド','0')===true&&state.gearStock15['ゴールド']===0);
 set('iLv','');set('iSP0','');check('individual optional blank persists',saveIndividual('ioperation1')===true&&state.individuals[0].lv===''&&state.individuals[0].skills[0].sp==='');
 set('iLv','100');set('iSP0','99');check('individual valid values persist',saveIndividual('ioperation1')===true&&state.individuals[0].lv==='100'&&state.individuals[0].skills[0].sp==='99');
 set('iLv','');el('iLv').validity={badInput:true};{const before=snapshot();check('individual browser bad input is rejected',saveIndividual('ioperation1')===false&&snapshot()===before);}delete el('iLv').validity;
 set('iLv','100');set('iGoal','');check('unassign before lowering goal',saveIndividual('ioperation1')===true&&goalReserveNext3211(state,'goals','64','3')?.goals['64']===3);
 state=fresh();state.mode='s';state.roadStage30=6;state.regionLimit=5;calcCache3170=null;recompute();
 const childId=Object.keys(plan.fusions).find(k=>{const ps=recipe(k,state.mode);return get(plan.fusions,k)>0&&Object.hasOwn(M,k)&&ps.length===2&&ps[0]!==ps[1]&&ps.every(p=>Object.hasOwn(M,p)&&p!==k&&!get(state.goals,p));});
 if(childId){
  const ps=recipe(childId,state.mode);
  state.stock=Object.fromEntries([...ps.map(k=>[k,1]),[childId,0]]);state.individuals=ps.map((k,i)=>cleanIndividual({uid:'ifusion'+i,species:k,lv:10}));
  calcCache3170=null;recompute();
  const beforeFusion=JSON.stringify([state.stock,state.individuals]);
  const selected=state.individuals.slice();
  const next=fusionState3211(childId,selected);
  check('fusion consumes exact two selected parents',!!next&&ps.every(k=>get(next.stock,k)===0)&&get(next.stock,childId)===1&&next.individuals.length===0,{childId,ps,canFuse:canFuse(childId)});
  selected[0].lock=true;check('fusion rejects locked parent',fusionState3211(childId,selected)===null);selected[0].lock=false;
  check('fusion rejects duplicate parent',fusionState3211(childId,[selected[0],selected[0]])===null);
  if(next){state=next;const undo=fusionUndoState3211();check('fusion undo restores exact quantities and individuals',!!undo&&JSON.stringify([undo.stock,undo.individuals])===beforeFusion);}
  else check('fusion undo restores exact quantities and individuals',false);
 }else check('fusion fixture found',false);


 {
 // Continuous transactions and simulated browser persistence.
 state=fresh();state.mode='s';state.roadStage30=6;state.regionLimit=5;calcCache3170=null;recompute();
 const target=ROOTS.find(k=>{const ps=recipe(k,'s');return ps.length===2&&ps[0]!==ps[1]&&ps.every(p=>Object.hasOwn(M,p)&&p!==k);});
 if(!target)throw Error('No two-parent goal fixture');
 const parents=recipe(target,'s');state.goals={[target]:100};state.stock={[target]:0,...Object.fromEntries(parents.map(k=>[k,100]))};
 state.individuals=[];storageBaseline3170=localStorage.getItem(STORAGE);pendingOriginal32125=null;storageBlocked20=false;saveOK=true;tab='individual';
 let fusionCount=0,undoCount=0,checksOk=true;
 for(let n=0;n<35;n++){
  calcCache3170=null;recompute();const next=fusionState3211(target,[]);
  if(!next||!replaceState20(next)){checksOk=false;break;}fusionCount++;
  if(!stockValid3170(state))checksOk=false;
 }
 check('35 continuous fusion transactions',checksOk&&fusionCount===35&&get(state.stock,target)===35&&parents.every(k=>get(state.stock,k)===65),{count:fusionCount,target,parents});
 check('history retains 30 most recent records',state.history.length===30);
 const smallReload=validateBackup20(JSON.parse(localStorage.getItem(STORAGE)));
 check('continuous fusion save round trip',jsonEqual3227(smallReload.data,state)&&smallReload.notes.length===0);
 state=smallReload.data;
 for(let n=0;n<30;n++){const prev=fusionUndoState3211();if(!prev||!replaceState20(prev))break;undoCount++;}
 check('30 continuous undo transactions',undoCount===30&&get(state.stock,target)===5&&parents.every(k=>get(state.stock,k)===95)&&state.history.length===0,undoCount);
 let editCount=0;const startOne=get(state.stock,'1');
 for(let n=0;n<100;n++){const next=stockDelta3197(state,'1',1);if(!next||!replaceState20(next))break;editCount++;}
 check('100 sequential inventory registrations',editCount===100&&get(state.stock,'1')===startOne+100&&stockValid3170(state),editCount);
 // Large fixture: 2,000 stable ledger rows; 30 valid two-parent quantity transactions.
 const big=fresh();big.mode='s';big.goals={[target]:100};big.roadStage30=6;big.stock={[target]:30,...Object.fromEntries(parents.map(k=>[k,70]))};
 const bigIds=Object.keys(M).filter(k=>k!==target&&!parents.includes(k));
 for(let i=0;i<2000;i++){const id=bigIds[i%bigIds.length];add(big.stock,id,1);big.individuals.push(cleanIndividual({uid:'istress'+i,species:id,lv:25,nick:'耐久テスト'+i,lock:i%4===0}));}
 for(let n=0;n<30;n++)big.history.push({id:target,before:{[target]:n,...Object.fromEntries(parents.map(k=>[k,100-n]))},after:{[target]:n+1,...Object.fromEntries(parents.map(k=>[k,99-n]))},individualsBefore:big.individuals.slice(),individualsAfter:big.individuals.slice(),at:'2026-12-07T00:00:00.000Z'});
 const legacy=JSON.stringify(big),packed=packState3227(big),parsed=JSON.parse(packed),unpacked=unpackHistory3227(parsed);
 check('large history retains all 30 records',unpacked.history.length===30&&unpacked.history.every(h=>h.individualsBefore.length===2000&&h.individualsAfter.length===2000));
 const {version:decodedVersion,...decoded}=unpacked;
 check('large lossless compression',jsonEqual3227(big,decoded),{legacyChars:legacy.length,packedChars:packed.length,percent:Math.round((1-packed.length/legacy.length)*10000)/100});
 check('compressed storage under simulated 5 MiB for current and recovery',(packed.length+packState3227(big,true).length)*2<5*1024*1024);
 check('packed version is explicitly 31',parsed.version===31&&parsed.historyLedger3227.format===1);
 // Changed and removed records, order, and a new UID.
 const changed=fresh();changed.stock={'1':2,'2':1};const records=Array.from({length:4},(_,i)=>cleanIndividual({uid:'ichange'+i,species:'1',lv:20+i}));
 changed.individuals=[records[3],{...records[1],lv:'50'},cleanIndividual({uid:'inew',species:'2'})];
 changed.history=[{id:'2',before:{'1':4,'2':0},after:{'1':2,'2':1},individualsBefore:records,individualsAfter:changed.individuals,at:'2026-12-07T00:00:00.000Z'}];
 const changedDecoded=unpackHistory3227(JSON.parse(packState3227(changed)));
 check('changed records and order round trip',jsonEqual3227(changed.history,changedDecoded.history));
 const corrupt=JSON.parse(packState3227(changed));corrupt.history[0].individualsBefore=[999999];
 check('corrupt reference rejected',(()=>{try{unpackHistory3227(corrupt);return false;}catch(e){return true;}})());
 check('wrong compact version rejected',(()=>{try{unpackHistory3227({...parsed,version:30});return false;}catch(e){return true;}})());
 check('missing compact dictionary rejected',(()=>{try{unpackHistory3227({version:31});return false;}catch(e){return true;}})());
 const legacyResult=validateBackup20({...changed,version:30});
 check('legacy full snapshots still load',legacyResult.data.history.length===1&&legacyResult.data.history[0].individualsBefore.length===4);
 const compactSmall=validateBackup20(JSON.parse(packState3227(legacyResult.data,true)));
 check('compact restore retains legacy history and no migration warning',jsonEqual3227(legacyResult.data,compactSmall.data)&&compactSmall.notes.length===0);
 state=big;storageBaseline3170=localStorage.getItem(STORAGE);pendingOriginal32125=null;saveOK=true;storageBlocked20=false;
 check('large history saves to mock storage',save()===true&&localStorage.getItem(STORAGE).length===packed.length);
 load20();
 check('large history reload without migration',saveOK&&!storageBlocked20&&pendingOriginal32125===null&&state.history.length===30&&state.individuals.length===2000);
 const restoredBig=fusionUndoState3211();
 check('large history undo preserves individual records',!!restoredBig&&restoredBig.history.length===29&&get(restoredBig.stock,target)===29&&jsonEqual3227(restoredBig.individuals,big.individuals));
 }


 {
 // Use an independent large fixture with deliberately duplicated history objects.
 const sample=fresh();sample.mode='s';sample.roadStage30=6;sample.goals={'64':100};
 sample.stock={'64':30,'63':70,'363':70,'1':2000};
 sample.individuals=Array.from({length:2000},(_,i)=>cleanIndividual({uid:'imem'+i,species:'1',nick:'履歴'+i,lv:20,lock:i%4===0,skills:[{name:'記録',sp:10}]}));
 for(let n=0;n<30;n++)sample.history.push({id:'64',before:{'64':n,'63':100-n,'363':100-n},after:{'64':n+1,'63':99-n,'363':99-n},individualsBefore:JSON.parse(JSON.stringify(sample.individuals)),individualsAfter:JSON.parse(JSON.stringify(sample.individuals)),at:'2026-12-07T00:00:00.000Z'});
 const uniqueRows=h=>new Set(h.flatMap(x=>[...x.individualsBefore,...x.individualsAfter])).size;
 const beforeRows=uniqueRows(sample.history);
 const optimized=cloneState3228(sample),afterRows=uniqueRows(optimized.history);
 check('history object sharing count',beforeRows===120000&&afterRows===2000,{beforeRows,afterRows});
 check('sharing preserves every history field',jsonEqual3227(sample,optimized));
 const oldHistory=optimized.history,oldEntry=oldHistory[0],row=oldEntry.individualsBefore[0];
 const cloned=cloneState3228(optimized);
 check('transaction reuses immutable entries',cloned.history!==oldHistory&&cloned.history.every((x,i)=>x===oldHistory[i]));
 check('history records deeply immutable',Object.isFrozen(oldEntry)&&Object.isFrozen(oldEntry.individualsBefore)&&Object.isFrozen(row)&&Object.isFrozen(row.skills)&&Object.isFrozen(row.skills[0]));
 cloned.individuals[0].skills[0].sp='99';cloned.individuals[0].lock=false;cloned.stock['1']++;
 check('live edits cannot modify history or previous state',row.skills[0].sp==='10'&&row.lock===true&&optimized.individuals[0].skills[0].sp==='10'&&optimized.stock['1']===2000);
 const sig=stateSignature3228(optimized);
 check('compact signature is materially smaller',sig.length<JSON.stringify(sample).length/10,{compactChars:sig.length,expandedChars:JSON.stringify(sample).length});
 check('signature unchanged for independent identical clone',sig===stateSignature3228(cloneState3228(optimized)));
 check('signature changes with live individual and stock edits',sig!==stateSignature3228(cloned));
 const changedHistory=cloneState3228(optimized);changedHistory.history.pop();
 check('signature changes when history changes',sig!==stateSignature3228(changedHistory));
 const round=validateBackup20(JSON.parse(packState3227(optimized,true)));
 check('compressed load shares immutable rows',uniqueRows(round.data.history)===2000&&round.notes.length===0);
 check('packed compatibility preserved',packState3227(optimized)===packState3227(sample)&&jsonEqual3227(round.data,optimized));
 state=optimized;storageBaseline3170=localStorage.getItem(STORAGE);saveOK=true;storageBlocked20=false;pendingOriginal32125=null;tab='individual';calcCache3170=null;recompute();
 const next=fusionState3211('64',[]);
 check('large history next fusion preserves older entries',!!next&&next.history.length===30&&next.history[0]===oldHistory[1]&&uniqueRows(next.history)===2000);
 if(next){
  check('large fusion commits and rereads',replaceState20(next)&&jsonEqual3227(validateBackup20(JSON.parse(localStorage.getItem(STORAGE))).data,state));
  const undo=fusionUndoState3211();
  check('large history undo after optimization',!!undo&&undo.stock['64']===30&&undo.individuals.length===2000&&undo.history.length===29);
  if(undo){undo.individuals[0].skills[0].sp='50';check('undo ledger is mutable and isolated',undo.individuals[0].skills[0].sp==='50'&&state.history.at(-1).individualsBefore[0].skills[0].sp==='10');}
  else check('undo ledger is mutable and isolated',false);
 }else{check('large fusion commits and rereads',false);check('large history undo after optimization',false);check('undo ledger is mutable and isolated',false);}
 const countBefore=state;
 const qtyNext=stockDelta3197(state,'1',1);
 check('quantity update shares historical entries',!!qtyNext&&qtyNext.history.every((x,i)=>x===countBefore.history[i]));
 const receipt=makeReceipt3189(state,qtyNext,'1',1);
 check('compact acquisition receipt supports undo',!!receipt&&jsonEqual3227(undoState3189(qtyNext,receipt),state));
 const stale=cloneState3228(qtyNext);stale.individuals[0].lv='33';
 check('compact acquisition receipt rejects later edits',undoState3189(stale,receipt)===null);
 }


 {
 // Ver.3.22.9: cache keys must retain exact values, order and persistence bytes.
 const sample=fresh();sample.mode='s';sample.goals={'64':100};sample.stock={'64':2,'63':98,'363':98,'1':2};
 sample.individuals=[cleanIndividual({uid:'icache1',species:'1',lv:20,skills:[{name:'cache',sp:10}]}),cleanIndividual({uid:'icache2',species:'1',lv:21})];
 for(let n=0;n<2;n++)sample.history.push({id:'64',before:{'64':n,'63':100-n,'363':100-n},after:{'64':n+1,'63':99-n,'363':99-n},individualsBefore:sample.individuals.slice(),individualsAfter:sample.individuals.slice(),at:'2026-12-07T00:00:00.000Z'});
 const s=cloneState3228(sample),raw=x=>JSON.parse(JSON.stringify(x)),exact=x=>packState3227(x)===packState3227(raw(x));
 const initial=packState3227(s);
 check('3229 repeated signature byte equality',initial===stateSignature3228(s)&&initial===packState3227(s,true)&&exact(s));
 s.stock['1']++;check('3229 in-place stock invalidation',initial!==packState3227(s)&&exact(s));
 s.stock['1']--;check('3229 stock reversal returns original bytes',initial===packState3227(s));
 s.individuals[0].skills[0].sp='99';check('3229 nested skill invalidation',initial!==packState3227(s)&&exact(s));
 s.individuals[0].skills[0].sp='10';s.individuals[0].lock=true;
 check('3229 nested protection invalidation',initial!==packState3227(s)&&exact(s));
 s.individuals[0].lock=false;s.individuals.reverse();
 check('3229 ledger order invalidation',initial!==packState3227(s)&&exact(s));
 s.individuals.reverse();s.history.reverse();
 check('3229 history order invalidation',initial!==packState3227(s)&&exact(s));
 s.history.reverse();s.history.pop();
 check('3229 history removal invalidation',initial!==packState3227(s)&&exact(s));
 const unsealed=raw(sample),unsealedBefore=packState3227(unsealed);
 unsealed.history[0].individualsBefore[0].skills[0].sp='77';
 check('3229 mutable history bypasses cache',unsealedBefore!==packState3227(unsealed)&&unpackHistory3227(JSON.parse(packState3227(unsealed))).history[0].individualsBefore[0].skills[0].sp==='77');
 const alias=cloneState3228(sample);alias.individuals[0]=alias.history[0].individualsBefore[0];
 check('3229 frozen live alias safely bypasses cache',exact(alias));
 const empty=fresh();
 check('3229 legacy no-history format unchanged',packState3227(empty)===JSON.stringify(empty)&&packState3227(empty,true)===JSON.stringify({version:30,...empty}));
 const before=cloneState3228(sample),next=stockDelta3197(before,'1',1),r=makeReceipt3189(before,next,'1',1);
 check('3229 receipt preserves exact original snapshot',!!r&&jsonEqual3227(undoState3189(next,r),before));
 const invalid=cloneState3228(next);invalid.individuals[0].skills[0].sp='66';
 check('3229 receipt rejects unrelated nested changes',makeReceipt3189(before,invalid,'1',1)===null);
 for(let i=0;i<5;i++){const varied=cloneState3228(sample);varied.individuals[0].lv=String(30+i);packState3227(varied);}
 check('3229 cache bounded',packCache3229.length<=2&&packCache3229.every(e=>e.snapshots.length<=2));
 const legacyRaw=JSON.stringify({...fresh(),version:30,unknown3229:'migration preservation'});
 localStorage.setItem(STORAGE,legacyRaw);storageBlocked20=false;load20();
 check('3229 migration warning still preserves exact original',saveOK&&pendingOriginal32125===legacyRaw&&migrationNote20.includes('unknown3229'));
 check('3229 original archived before replacement',save()===true&&migrationArchive32125().includes(legacyRaw)&&pendingOriginal32125===null);
 const compact=packState3227(cloneState3228(sample));
 localStorage.setItem(STORAGE,compact);storageBlocked20=false;load20();
 check('3229 compact load has no false migration',saveOK&&!storageBlocked20&&pendingOriginal32125===null&&state.history.length===2&&state.individuals.length===2);
 }


 {
 // Restore missing Ver.3.22.10 OCR/stock review tests.
 const r=photoParse3230('スライム\nス ラ イ ム\nメタルスライム × ２\nドラゴン Lv. 25\nスライムベス 3体\nスライムらしきもの\n123\nスライム × 0');
 const q=Object.fromEntries(r.rows.map(x=>[x.id,x.n]));
 check('3230 exact name and explicit count aggregation',q['1']===2&&q['33']===2&&q['94']===1&&q['17']===3&&r.total===8);
 check('3230 unknown text not auto matched',r.unknown.length===3);
 check('3230 no substring matching',photoParse3230('メタルスライム').rows.length===1&&photoParse3230('メタルスライム').rows[0].id==='33');
 check('3230 ambiguous name rejected',photoParse3230('テスト',new Map([['テスト',['1','33']]])).rows.length===0);
 check('3230 overflow rejected',photoParse3230('スライム × 99999\nスライム').total===99999&&photoParse3230('スライム × 99999\nスライム').unknown.length===1);
 check('3230 input limit',(()=>{try{photoParse3230('a'.repeat(100001));return false;}catch(e){return true;}})());
 const f=fresh();f.stock={'1':5,'33':3,'94':2};f.individuals=[cleanIndividual({uid:'iphoto',species:'1',lock:true})];f.reserve={'1':1};
 const prev=JSON.stringify(f),draft={sig:stateSignature3228(f),rows:[{id:'1',n:2},{id:'33',n:1}]};
 const next=photoDraftNext3230(f,draft,[{id:'1',value:'2'}]);
 check('3230 absolute count not additive',!!next&&next.stock['1']===2);
 check('3230 unselected stock preserved',!!next&&next.stock['33']===3&&next.stock['94']===2);
 check('3230 original state and individual lock preserved',!!next&&JSON.stringify(f)===prev&&jsonEqual3227(next.individuals,f.individuals)&&jsonEqual3227(next.reserve,f.reserve));
 check('3230 ledger floor',photoDraftNext3230(f,draft,[{id:'1',value:'0'}])===null);
 check('3230 duplicate id rejected',photoDraftNext3230(f,draft,[{id:'1',value:'2'},{id:'1',value:'3'}])===null);
 check('3230 invalid virtual ids rejected',photoNext3230(f,[{id:'__proto__',value:'4'}])===null&&photoNext3230(f,[{id:'1~1',value:'4'}])===null);
 check('3230 unrecognized id rejected',photoDraftNext3230(f,draft,[{id:'94',value:'5'}])===null);
 check('3230 fractional quantity rejected',photoDraftNext3230(f,draft,[{id:'1',value:'1.5'}])===null);
 const edited=cloneState3228(f);edited.stock['94']++;
 check('3230 stale preview refused',photoDraftNext3230(edited,draft,[{id:'1',value:'2'}])===null);
 check('3230 empty selection refused',photoDraftNext3230(f,draft,[])===null);
 check('3230 same count is no-op',photoDraftNext3230(f,draft,[{id:'1',value:'5'}])===null);
 state=f;tab='stock';calcCache3170=null;recompute();render();
 check('3230 stock shortcut generated',document.getElementById('main').innerHTML.includes('openPhoto3230()'));
 tab='gallery';render();check('3230 gallery shortcut generated',document.getElementById('main').innerHTML.includes('openPhoto3230()'));
 document.getElementById('photoText3230').value='スライム\nスライム\n不明';
 const preview=photoAnalyze3230();
 check('3230 review unselected and unknown',preview.total===2&&document.getElementById('photoResults3230').innerHTML.includes('photoCheck3230_1')&&!document.getElementById('photoResults3230').innerHTML.includes('type="checkbox" checked')&&document.getElementById('photoResults3230').innerHTML.includes('不明'));
 photoInvalidate3230();check('3230 editing invalidates review',photoDraft3230===null&&document.getElementById('photoCommit3230').disabled===true);
 storageBlocked20=false;saveOK=true;pendingOriginal32125=null;storageBaseline3170=localStorage.getItem(STORAGE);
 check('3230 atomic persistence and reload',!!next&&replaceState20(next)&&jsonEqual3227(validateBackup20(JSON.parse(localStorage.getItem(STORAGE))).data,next));
 }
 {
 state=fresh();state.mode='s';state.roadStage30=0;state.regionLimit=0;calcCache3170=null;recompute();
 const snapshot=stateSignature3228(state),g=allRail35().goals['107'],routes=goalRouteOptions3231('107');
 check('3231 catalog route 83+267 in scout mode',routes.some(v=>rawParts(v).join(',')==='83,267')&&rawRecipe('107','s').length===0);
 const progress=goalProgress3231(g,0);
 check('3231 future goal does not show zero total',progress.all.total>0&&progress.now.total===0&&progress.later===progress.all.total);
 const card=goalCard35(g,0);
 check('3231 full period and current stage both visible',card.includes('全期間の残り')&&card.includes('現在の地方までの工程なし'));
 const all=goalsList35();
 check('3231 all 26 goal cards have three shortcuts',Object.keys(allRail35().goals).length===26&&(all.match(/class="goalCapture3231"/g)||[]).length===26&&(all.match(/class="goalFusion3231"/g)||[]).length===26&&(all.match(/class="goalTree3231"/g)||[]).length===26);
 check('3231 quantities remain 29',sum(state.goals)===29);
 check('3231 direct route names exact location and strong enemy',goalRouteDirect3231('107').includes('タイボク/シデン棚田(昼夜・強敵)')&&goalRouteDirect3231('107').includes('後の地方'));
 check('3231 alternate parents named',goalRouteFusion3231('107').includes('スカイドラゴン')&&goalRouteFusion3231('107').includes('シードッグ')&&goalRouteFusion3231('107').includes('別の登録候補'));
 check('3231 open direct dialog',openGoalRoute3231('107','direct')===true&&document.getElementById('goalRoute3231').open&&document.getElementById('goalRouteBody3231').innerHTML.includes('シデン棚田'));
 check('3231 open fusion dialog',openGoalRoute3231('107','fusion')===true&&document.getElementById('goalRouteBody3231').innerHTML.includes('シードッグ'));
 check('3231 parent drilldown displays both routes',goalRouteDrill3231('83')===true&&document.getElementById('goalRouteBody3231').innerHTML.includes('直接入手候補'));
 check('3231 cycle drill blocked',goalRouteDrill3231('107')===false);
 check('3231 parent back restores same goal',goalRouteBack3231()===true&&document.getElementById('goalRouteTitle3231').textContent.includes('ワイバーンドッグ'));
 check('3231 invalid species rejected',openGoalRoute3231('__proto__','direct')===false&&goalRouteOptions3231('1~1').length===0);
 tab='goals30';roadStack30=[];
 check('3231 reference tree opens only selected goal',openGoalFullTree3231('107')===true&&tab==='tree3164'&&treeFocus3165==='107'&&treeMode3164==='reference'&&treeVisibleGroups3165().length===1);
 check('3231 full tree shortcut preserves state',stateSignature3228(state)===snapshot);
 state.roadStage30=null;
 check('3231 unset stage distinguished',goalProgress3231(g).now===null&&goalCard35(g).includes('現在の進行地方を設定'));
 state.roadStage30=2;
 check('3231 reached capture stage labeled',goalRouteDirect3231('107').includes('到達地方の候補'));
 const four=Object.keys(M).find(id=>goalRouteOptions3231(id).some(v=>rawParts(v).length===4));
 check('3231 four-parent route explicitly explained',!!four&&goalRouteFusion3231(four).includes('指定祖父母4体'));
 }

 return results;
 })();`;
 const el=()=>({innerHTML:"",value:"",textContent:"",open:false,children:[],remove(){},close(){this.open=false},showModal(){this.open=true},insertAdjacentHTML(){},scrollIntoView(){},append(){},appendChild(){},classList:{add(){},remove(){},toggle(){},contains(){return false}},style:{},querySelectorAll:()=>[],querySelector:()=>el(),addEventListener(){},setAttribute(){},removeAttribute(){},dataset:{},focus(){}});
 // Use a real DOM implementation for HTML template parsing and transformations.
 const {JSDOM}=require("jsdom");
 const templateDocument=new JSDOM("").window.document;
 const elements=new Map();
 const document={getElementById(id){if(!elements.has(id))elements.set(id,el());return elements.get(id)},querySelector:()=>el(),querySelectorAll:()=>[],createElement:tag=>["template","details","summary","small"].includes(String(tag).toLowerCase())?templateDocument.createElement(tag):el(),addEventListener(){},body:el(),documentElement:el()};
 const mem=new Map(),storage={getItem:k=>mem.get(k)??null,setItem:(k,v)=>mem.set(k,v),removeItem:k=>mem.delete(k)};
 const window={addEventListener(){},scrollTo(){},location:{},matchMedia:()=>({matches:false})};
 // Observer delivery is browser-only; exercise it in real Chromium/WebKit QA, not the synthetic DOM.
 class MockMutationObserver { constructor(callback){if(typeof callback!=="function")throw TypeError("Observer callback required");this.callback=callback;} observe(target,options){if(!target||!options)throw TypeError("Observer target/options required");} disconnect(){} takeRecords(){return [];} }
 return new Function("window","document","localStorage","sessionStorage","location","navigator","history","requestAnimationFrame","setTimeout","clearTimeout","scrollY","CSS","MutationObserver",code+"\n"+checks)(window,document,storage,storage,{},{},{},()=>0,()=>0,()=>{},0,{escape:s=>s},MockMutationObserver);
}
const fs=require('node:fs'),path=require('node:path');
const result=runRegression(fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8'));
for(const c of result)console.log((c.ok?'PASS ':'FAIL ')+c.name+(c.details===undefined?'':' '+JSON.stringify(c.details)));
console.log(result.filter(c=>c.ok).length+'/'+result.length+' passed');
process.exitCode=result.some(c=>!c.ok)?1:0;
