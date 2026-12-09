from pathlib import Path
import re, tempfile, subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
    global s
    assert s.count(a)==1, ('anchor',a[:100],s.count(a))
    s=s.replace(a,b,1)
rep("Ver.3.22.103</title>","Ver.3.22.104</title>")
rep("const VERSION3280='3.22.103';","const VERSION3280='3.22.104';")
rep("function atlasIds3200(){\n let ids=atlasQuery3200.trim()?searchMatches30(atlasQuery3200):Object.keys(M);",r"""let atlasSearchScope3304='name';
function atlasSearch3304(q,scope='name'){
 const id=dexQuery3200(q),k=normalize30(q);
 if(!k)return Object.keys(M);
 if(scope==='all')return searchMatches30(q);
 if(scope==='name'&&id!==null)return Object.hasOwn(M,id)?[id]:[];
 if(scope==='skill')return Object.keys(M).filter(id=>(M[id].sk||[]).some(t=>normalize30(t).includes(k)));
 if(scope==='place')return Object.keys(M).filter(id=>allLoc(M[id]).some(t=>normalize30(t).includes(k)));
 return Object.keys(M).filter(id=>normalize30(M[id].n).includes(k)).sort((a,b)=>{
  const score=id=>normalize30(M[id].n)===k?0:normalize30(M[id].n).startsWith(k)?1:2;
  return score(a)-score(b)||Number(a)-Number(b);
 });
}
function atlasScope3304(v){
 if(!['name','skill','place','all'].includes(v))return false;
 atlasSearchScope3304=v;atlasPage3200=0;
 const el=document.getElementById('atlasSearch3281');if(el)el.placeholder=({name:'名前・図鑑番号',skill:'スキル名',place:'出現場所・条件',all:'名前・番号・スキル・場所'})[v];
 refreshAtlas3200();return true;
}
function atlasIds3200(){
 let ids=atlasQuery3200.trim()?atlasSearch3304(atlasQuery3200,atlasSearchScope3304):Object.keys(M);""")
rep('placeholder="名前・番号・スキル・場所" aria-label="モンスター検索"','placeholder="'+chr(39)+'+esc(({name:'+chr(39)+'名前・図鑑番号'+chr(39)+',skill:'+chr(39)+'スキル名'+chr(39)+',place:'+chr(39)+'出現場所・条件'+chr(39)+',all:'+chr(39)+'名前・番号・スキル・場所'+chr(39)+'})[atlasSearchScope3304])+'+chr(39)+'" aria-label="モンスター検索"')
rep(" '<div class=\"atlasFilters3281\"><label>所持", """ '<label class="atlasScope3304">検索対象<select aria-label="検索対象" onchange="atlasScope3304(this.value)">'+atlasOptions3281([['name','名前・図鑑番号'],['skill','スキル'],['place','出現場所・条件'],['all','すべて']],atlasSearchScope3304)+'</select></label>'+
 '<div class="atlasFilters3281"><label>所持""")
rep('<button type="button" data-acquisition-log3301 onclick="openAcqLog3301()">追加履歴</button>','<button type="button" data-acquisition-log3301 onclick="openAcqLog3301()">追加履歴</button><button type="button" data-metal-guide3304 onclick="openMetalGuide3304()">レベル上げ・メタル狩り</button><button type="button" data-metal-plan3304 onclick="openMetalPlan3304()">メタル狩り専用配合</button>')
rep("\nload20();\nwindow.PlannerTest=",r"""
/* 3.22.104: read-only field guide. DQM4 only, no assumptions about unlocked areas. */
const metalGuide3304=[
 {name:'メタルスライム',xp:'約4,000 EXP（タイボク）',unlock:'マルタ地方クリア後',areas:'カレキ：カレキ平原・ジメジメ湿原／マルタ：トコナッツ海岸／タイボク：シデン棚田・ヒガンノ竹林・からくり庭園',steps:[['荒れたあぜ道','水田沿いの石垣を越え、分岐付近の田んぼを確認'],['崖下の灯籠','竹林の東側にある赤い花の付近を確認'],['屋敷への裏道','川沿いを進み、平たい岩で渡った先の草地を確認']],reset:'タイボク以外へルーラ → タイボクへ戻る'},
 {name:'はぐれメタル',xp:'約36,000 EXP',unlock:'ジュヒョウ地方到達後',areas:'ジュヒョウ：シバレル雪原・ゴウセツ岳',steps:[['青き花道','東のはしごを上がり、雪原を確認'],['吹雪の山腹','東の生命樹の根・はしご周辺を確認']],reset:'ジュヒョウ以外へルーラ → 2地点を再確認'},
 {name:'メタルキング',xp:'約410,000 EXP',unlock:'タイジュ地方到達後',areas:'タイジュ：リョクオー平野・もぎもぎ台地・ネクタリア湖',steps:[['甘党の抜け道','右へ進み、洞窟を抜けた先の大きなキャベツの間を確認'],['毒リンゴの森','西へ進み、もぎもぎ台地の草地を確認'],['果汁滝のほとり','北の果樹・石段周辺を確認']],reset:'タイジュ以外（例：ジュヒョウ）へルーラ → 3地点を再確認'}
];
const metalBuilds3304=[
 {name:'おおきづち',phase:'序盤・低コスト',get:'カレキ平原（昼）でスカウト',skill:'Lv20でメタルハンター。会心率アップ大も活用。',target:'マルタクリア前は通常戦で育成。'},
 {name:'クロコマーチ',phase:'序盤・即戦力',get:'トコナッツ海岸（昼）でスカウト',skill:'Lv1からメタルキラー。',target:'すばやさアップ系の継承素材にも。'},
 {name:'メタルハンター',phase:'中盤',get:'トルトリーナ × さまようよろい',skill:'Lv20のメタルハンター＋剣術のさみだれ斬り。',target:'後のキラーマシン系配合にも利用可能。'},
 {name:'メタルスライム',phase:'中盤以降・単体討伐',get:'タイボクなどでスカウト／ちいさなメダル13枚',skill:'居合一閃（サムライ・剣闘士・ジェネラル等）＋すばやさアップ4・3。',target:'性格ちょとつもうしん、素早さのかんむり、素早さ1150以上を育成目標。'},
 {name:'はぐれメタル',phase:'終盤・優先育成',get:'メタルスライム × メタルスライム／ジュヒョウでスカウト',skill:'ストーム（イオグランデ）＋すばやさアップ4・3。Lv40で爆発ブレイク大。',target:'素早さ1010以上・賢さ680以上が目安。先制安定のため1150以上を目標に調整。性格ちょとつもうしん、素早さのかんむり。'},
 {name:'メタルキング',phase:'終盤・MP持続型',get:'はぐれメタル × はぐれメタル／タイジュでスカウト',skill:'はかいのひとみ（クラッシャー・デストロイ等）＋消費MP半分＋自動MP回復。',target:'特技ダメージはレベル依存。素早さを確保し、MP回復が追いつくか実戦確認。'}
];
function metalBuildHTML3304(){
 return '<article class="panel"><h3>準備するモンスター・育成レシピ</h3><p>終盤の優先案：Sサイズのはぐれメタルを狩り役にし、必要なら補助攻撃役を1体、残りを育成枠にする。先制・撃破率を確認し、安定するなら狩り役1体で周回。</p>'+metalBuilds3304.map(g=>{
 const id=Object.keys(M).find(id=>M[id].n===g.name);
 const owned=id?get(state.stock,id):0;
 return '<details class="metalBuild3304"><summary>'+esc(g.name)+' ／ '+esc(g.phase)+(id?' ／ 所持 '+owned+'体':'')+'</summary><div class="row">'+(id?art(id):'')+'<div class="grow"><small>入手・配合</small><b>'+esc(g.get)+'</b></div></div><small>スキル・特技</small><p>'+esc(g.skill)+'</p><small>育成の目安</small><p>'+esc(g.target)+'</p></details>';
 }).join('')+'<p>素早さアップ4・3の継承元候補：アクアスライム、スピンスライム、クロコマーチ（すばやさアップ1から育成）。素早さの数値は攻略サイトの目安で、確定先制や一撃撃破を保証しない。</p><small>参考：<a href="https://game8.jp/dqm4/850936" target="_blank" rel="noopener noreferrer">はぐれメタル育成</a> ／ <a href="https://hyperwiki.jp/dqm4/monster/mn339/" target="_blank" rel="noopener noreferrer">メタルキング配合</a> ／ <a href="https://gamerch.com/monsters4/1038580" target="_blank" rel="noopener noreferrer">メタル狩り要員</a></small></article>';
}
/* Read-only walkthrough: no inventory integration, route search, or registration. */
function openMetalPlan3304(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 const steps=(rows)=>'<ol class="metalSteps3304">'+rows.map(([title,desc])=>'<li><b>'+esc(title)+'</b><p>'+esc(desc)+'</p></li>').join('')+'</ol>';
 const skill=(name,sp,note)=>'<div class="metalSkill3304"><b>'+esc(name)+'</b><strong>'+esc(sp)+'</strong><small>'+esc(note)+'</small></div>';
 const card=(name,sub,html)=>{const id=Object.keys(M).find(k=>M[k].n===name);return '<article class="panel metalManual3304"><div class="row">'+(id?art(id):'')+'<div class="grow"><h3>'+esc(name)+'</h3><small>'+esc(sub)+'</small></div></div>'+html+'</article>';};
 body.innerHTML='<section class="metalGuide3304" id="metalPlan3304"><button type="button" onclick="openMenu20()">‹ その他</button><h2>メタル狩り専用配合・育成手順</h2><p>読みながらゲーム内で配合する攻略手順書。所持数の入力や配合登録は不要。</p><button type="button" onclick="openMetalGuide3304()">狩り場・周回手順 ›</button>'+
 card('はぐれメタル','本命：Sサイズ・イオグランデで全体討伐',
 '<h4>完成スキル（3枠）</h4>'+skill('ストーム','150 SP','イオグランデ／75 SPで素早さ+20')+skill('すばやさアップ4','200 SP','素早さ+200')+skill('すばやさアップ3','150 SP以上','150 SPで素早さ上昇合計+80。200 SPで弱体化ガード大。')+
 '<h4>STEP 1　素材を集める</h4>'+steps([['メタルスライム2体','マルタクリア後のメタル狩りでスカウト。2体をLv10以上にする。はぐれメタルを直接スカウトできるなら、この配合は省略可能。'],['アクアスライム2体以上','マルタのうずしお海底（昼夜）でスカウト。すばやさアップ1を持つ個体を選ぶ。クロコマーチ、スピンスライムでも代用可能。'],['継承用の追加の親','低ランクで不要な個体を用意する。各配合は親2体ともLv10以上。']])+
 '<h4>STEP 2　すばやさアップ4を作る（A系統）</h4>'+steps([['アクアスライムA：アップ1に85 SP','相手の親をLv10以上にし、配合結果の中から低コストの子を選ぶ。スキル選択でアップ2を必ず選ぶ。'],['アップ2を持つ子：200 SP','再育成して別のLv10以上の親と配合し、アップ3を選ぶ。'],['アップ3を持つ子：200 SP','再育成して別のLv10以上の親と配合し、アップ4を選ぶ。A系統の完成。']])+
 '<h4>STEP 3　すばやさアップ3を別に作る（B系統）</h4>'+steps([['アクアスライムB：アップ1に85 SP','別の親と配合してアップ2を取得。'],['アップ2：200 SP','再配合してアップ3を取得。これ以上進化させず保管する。']])+
 '<p>同じスキルを両親が持つならSPを合算できる（85、200、200）。配合後はSPの引継ぎを確認して、不足分を育成する。</p>'+
 '<h4>STEP 4　はぐれメタルへ継承</h4>'+steps([['メタルスライム × メタルスライム','はぐれメタルを選ぶ。固有のストームを残す。'],['はぐれメタル × アップ4所持個体','ゲーム内で子にはぐれメタルが選べる組み合わせを確認してから配合。ストーム・アップ4を残す。'],['アップ4持ちのはぐれメタル × アップ3所持個体','同様にはぐれメタルが候補に出ることを確認。ストーム・アップ4・アップ3の3枠を選ぶ。']])+
 '<small class="warn">注意：アップ4・3の進化条件は確認済み。継承用の具体的な親種族によって子の候補は変わるため、はぐれメタルが候補に出ない場合は配合しない。最終2回の親の組み合わせは実機未検証。</small>'+
 '<h4>STEP 5　育成を完成させる</h4>'+steps([['Lv40以上','爆発ブレイク大を習得。ストーム150 SPでイオグランデを習得。'],['素早さ1150以上・賢さ680以上を目標','アップ4・3にSPを振り、性格ちょとつもうしん、素早さのかんむりで調整。攻略サイト間で先制目安に差があるため実戦確認。'],['実戦で試す','イオグランデでメタルキングを逃走前に倒せるか確認。メタルボディで消費MPが増えるので回復手段を用意。']]))+
 card('メタルハンター','序盤・中盤のつなぎ役',
 '<h4>完成までの配合例</h4>'+steps([['ズッキーニャを確保','カレキのスカウトパークにランダム出現（解放後）。配合するならドロザラー（カラット荒野・昼）×おおがらす（カラット荒野・昼夜）でズッキーニャが生まれた外部実機報告あり。親はLv10以上。配合画面で結果を確認。'],['くみひもこぞう × ズッキーニャ','たけやりへいを作る。'],['がいこつ × たけやりへい','さまようよろいを作る。攻撃力アップ1があるなら継承。'],['コドラ × どろにんぎょう','メタッピーを作る。'],['フェアリードラゴン × メタッピー','トルトリーナを作る。'],['トルトリーナ × さまようよろい','メタルハンターを作る。全工程で親はLv10以上。固有の剣術を選び、攻撃力アップ系は必要に応じて継承。']])+
 '<h4>スキル振り</h4>'+skill('剣術','20 SP','メタル斬り。85 SPでさみだれ斬り。')+'<p>Lv20でメタルハンターの特性も活用。途中素材が手元にある場合はその工程を省略。</p>')+
 card('メタルキング','任意：別の狩り役',
 '<h4>本体の入手・配合</h4>'+steps([['メタルスライム4体を用意','2体ずつ配合してはぐれメタルを2体作る。'],['はぐれメタル × はぐれメタル','両親をLv10以上にしてメタルキングを選ぶ。完成済みの狩り役は素材にしない。タイジュの直接スカウトやメダル50枚の景品でも入手可能。']])+
 '<h4>スキル構成</h4>'+skill('クラッシャー','はかいのひとみ','デストロイなど同じ特技を覚えるスキルでも可')+skill('電撃ガード','消費MP半分','パールスライムなどの所持スキル')+skill('MP吸収ガード','自動MP回復','フェアリードラゴンなどの所持スキル')+
 '<p>本体配合前に継承素材の個体が必要スキルを持つことを確認。3スキルを両親に分け、最終配合のスキル選択で全て選ぶ。具体的な最終親の組み合わせは未検証なので、候補にない場合は確定しない。</p><p>素早さ1150以上を目標に、MP消費と回復量を実戦で確認。</p>')+
 '<details><summary>参考資料・確認範囲</summary><p>2026年12月10日確認。ゲーム内で未検証の継承工程は条件付きの手順として明記。</p><p><a href="https://dqm4.gmnavi.jp/monster/zukkinya/" target="_blank" rel="noopener noreferrer">ズッキーニャの配合実機報告</a> ／ <a href="https://gamewith.jp/monsters4/575981" target="_blank" rel="noopener noreferrer">スカウトパーク</a></p><p><a href="https://dqm4.gmnavi.jp/monster/metaruhanta/" target="_blank" rel="noopener noreferrer">メタルハンターの具体的な配合例</a></p><p><a href="https://game8.jp/dqm4/850936" target="_blank" rel="noopener noreferrer">はぐれメタルの育成</a></p><p><a href="https://gamewith.jp/monsters4/576336" target="_blank" rel="noopener noreferrer">すばやさアップの進化条件</a></p><p><a href="https://hyperwiki.jp/dqm4/skill/sk141/" target="_blank" rel="noopener noreferrer">ストームの必要SP</a></p><p><a href="https://gamewith.jp/monsters4/563435" target="_blank" rel="noopener noreferrer">メタル狩りの推奨構成</a></p><p><a href="https://hyperwiki.jp/dqm4/monster/mn339/" target="_blank" rel="noopener noreferrer">メタルキングの配合</a></p></details></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;return true;
}
function openMetalGuide3304(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 body.innerHTML='<section class="metalGuide3304"><button type="button" onclick="openMenu20()">‹ その他</button><h2>レベル上げ・メタル狩り</h2><button type="button" onclick="openMetalPlan3304()">専用配合リスト・育成手順 ›</button><p>解放済みの地方から、最も経験値が多い周回先を選ぶ。経験値は目安。出現は抽選。</p>'+
 metalGuide3304.map(g=>{
 const id=Object.keys(M).find(id=>M[id].n===g.name);
 return '<article class="panel metalCard3304"><div class="row">'+(id?art(id):'')+'<div class="grow"><b>'+esc(g.name)+'</b><small>'+esc(g.unlock)+'</small><strong class="ok">'+esc(g.xp)+'</strong></div></div><small>'+esc(g.areas)+'</small><h4>おすすめ周回</h4><ol>'+g.steps.map(([a,b])=>'<li><b>'+esc(a)+'</b><small>'+esc(b)+'</small></li>').join('')+'</ol><div class="metalReset3304">'+esc(g.reset)+'</div></article>';
 }).join('')+
 metalBuildHTML3304()+
 '<article class="panel"><h3>効率を上げるコツ</h3><p>同じ地方のルーラだけでは再配置されないことがある。全地点を確認したら別地方を経由する。背後から接近し、逃走前に倒せるよう素早さとメタルに有効な攻撃を準備する。メタルキングは1戦に1〜4体出現する。経験値増加アイテムは効果・残り時間を確認して使用。</p><details><summary>有料DLC：メタル変化リング</summary><p>マルタ地方クリア後に使用可能。進行によって変化する種類が増える。フィールド上で約3分有効（戦闘中は時間が進まない）。再使用はプレイ時間30分経過後。地方移動やルーラで解除される。魔界到達後はタイジュのパインパレス・入口で使用し、近くの生命樹の根でMPを回復する方法が推奨される。</p></details></article>'+
 '<details><summary>攻略情報の出典（2026年12月10日確認）</summary><p>実測の最速ルートではなく公開攻略情報に基づく推奨。ゲーム内で出現条件を確認。</p><p><a target="_blank" rel="noopener noreferrer" href="https://game8.jp/dqm4/850062">Game8：メタル狩り・出現場所</a></p><p><a target="_blank" rel="noopener noreferrer" href="https://gamewith.jp/monsters4/563435">GameWith：レベル上げ</a></p><p><a target="_blank" rel="noopener noreferrer" href="https://game-cap.com/dqm4/exp.html">game-cap：メタルキング周回</a></p><p><a target="_blank" rel="noopener noreferrer" href="https://gameconductor.com/dqm4/beginner/level-up/">ゲームコンダクター：進行別経験値</a></p><p><a target="_blank" rel="noopener noreferrer" href="https://game8.jp/dqm4/839523">Game8：メタル変化リング</a></p></details></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;return true;
}

load20();
window.PlannerTest=""")
css=r"""
.atlas3281 .atlasScope3304{display:flex;align-items:center;gap:8px;font-size:12px;margin:6px 0;min-width:0}
.atlas3281 .atlasScope3304 select{flex:1;min-width:0;width:100%;font-size:16px}
.metalGuide3304{display:grid;gap:10px;min-width:0}
.metalGuide3304 .panel{margin:0;min-width:0}
.metalGuide3304 h2,.metalGuide3304 h3,.metalGuide3304 h4{margin:6px 0}
.metalGuide3304 p{margin:4px 0;line-height:1.55}
.metalGuide3304 small,.metalGuide3304 strong{display:block}
.metalGuide3304 ol{padding-left:24px;margin:6px 0}
.metalGuide3304 li{padding:4px 0}
.metalGuide3304 .metalReset3304{padding:8px;border:1px solid var(--line);border-radius:8px;color:#b8edff;font-size:13px}
.metalGuide3304 .metalBuild3304{border-top:1px solid var(--line);padding:8px 0}.metalGuide3304 .metalBuild3304 summary{font-weight:700;cursor:pointer;overflow-wrap:anywhere}.metalGuide3304 .metalBuild3304 .row{margin-top:8px}.metalGuide3304 .metalSkill3304{border-bottom:1px solid var(--line);padding:7px 0}.metalGuide3304 .metalSkill3304 strong{color:#b8edff}.metalGuide3304 .metalSteps3304 li{padding:8px 0;border-bottom:1px solid var(--line)}.metalGuide3304 .metalSteps3304 p{font-size:13px}.metalGuide3304 .metalStock3304{gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);padding:6px 0;min-width:0}.metalGuide3304 .metalStock3304 button{padding:5px 8px;min-height:36px}.metalGuide3304 .metalStock3304 .grow{min-width:80px;overflow-wrap:anywhere}.metalGuide3304 a{color:#a5d5fa;overflow-wrap:anywhere}
"""
s=s.replace("</style>",css+"</style>",1)
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if script.strip():
            js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
            subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.104 scoped search and metal guide; syntax OK')
