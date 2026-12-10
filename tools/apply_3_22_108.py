from pathlib import Path
import re,tempfile,subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('Ver.3.22.107</title>','Ver.3.22.108</title>')
rep("const VERSION3280='3.22.107';","const VERSION3280='3.22.108';")
rep('<button type="button" data-metal-plan3304 onclick="openMetalPlan3304()">メタル狩り専用配合</button>','<button type="button" data-metal-plan3304 onclick="openMetalPlan3304()">メタル狩り専用配合</button><button type="button" data-scout-guide3308 onclick="openScoutGuide3308()">スカウト特化育成</button>')
rep('\nload20();\nwindow.PlannerTest=',r"""
function openScoutGuide3308(){
 const body=document.getElementById('menuBody20');if(!body)return false;
 const row=(n,t)=>{const id=Object.keys(M).find(k=>M[k].n===n);return '<div class="row scoutRow3308">'+(id?art(id):'')+'<div class="grow"><b>'+esc(n)+'</b><small>'+esc(t)+'</small></div></div>';};
 const steps=xs=>'<ol>'+xs.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ol>';
 body.innerHTML='<section class="metalGuide3304 scoutGuide3308"><button type="button" onclick="openMenu20()">‹ その他</button><h2>スカウト特化育成</h2>'+
 '<article class="panel"><h3>序盤（Sサイズ4体）</h3>'+row('おおにわとり','2体／カレキ平原・昼夜／ロケットスタート')+row('ドラムゴート','1体／アニマルゾンビ × 物質系（Fランク条件を確認）／アッパー')+row('カバシラー','1体／自然系 × 悪魔系／ダウナー')+
 '<h4>育成・戦闘手順</h4>'+steps(['おおにわとりを2体スカウト。攻撃力を育成。','ドラムゴートのアッパーに50SP（バイキルト）。100SPでバイシオン。インテは30SP。','カバシラーにルカニを習得。代用：荒れ地の洞くつのメーダ（スリラー）。','敵HPを削る → バイキルト／インテ・ルカニ → スカウト。ロケットスタートは3ラウンド目まで。'])+'</article>'+
 '<article class="panel"><h3>中盤</h3>'+row('オヤカタきづち','おおきづち × ビッグももんじゃ／Sサイズを選択')+row('はぐれメタル','2体／メタルスライム × メタルスライム')+row('まおうのつかい','1体／ゾンビ系 × 悪魔系（片親Bランク）／弱体化ブレイク大')+
 steps(['ビッグももんじゃ：ももんじゃ × キングスライム。おおきづちはカレキ平原・昼。','オヤカタきづちを作り、攻撃力アップを継承。','はぐれメタル2体にかしこさアップを継承。','まおうのつかいにルカニ系を継承。実際のサイズで4枠に収める。'])+'</article>'+
 '<article class="panel"><h3>終盤：ゴールデンスライム×4（S）</h3>'+row('ゴールデンスライム','メタルキング × ゴールデンゴーレム')+
 '<h4>1体分の配合</h4>'+steps(['メタルスライム2体ずつ → はぐれメタル2体 → メタルキング。直接入手なら省略。','ようがんまじん × ひょうがまじん → 中間親A。','ゴーレム × シーゴーレム → 中間親B。','A × B → ゴールデンゴーレム（祖父母4体条件）。','メタルキング × ゴールデンゴーレム → ゴールデンスライム。各親Lv10以上。'])+
 '<h4>スキル進化・継承</h4>'+steps(['ホイミスライム（うずしお海底）等からかしこさアップ1所持個体を確保。','親合計85SPで配合 → アップ2。','親合計200SPで配合 → アップ3。','親合計200SPで配合 → アップ4。別系統でアップ3を残す。','インテリはりゅうはかせ等から継承。最終親にアップ4・3・第三スキルを揃える。最終種族が候補にあることを確認。'])+
 '<small class="warn">具体的な全継承親の組み合わせ：未検証。</small><h4>完成構成</h4><p>全4体：かしこさアップ4（200SP・+400）／3（200SP・+160）。2体：インテリ（3SP・インテラ）。残り2体：HP削り用攻撃スキル。</p><p>性格：れいせい。装備：賢さのかんむり。</p></article>'+
 '<article class="panel"><h3>スカウト手順</h3><p>フィールド：高攻撃力・高賢さのSサイズ4体。戦闘：HP削り → 肉 → バフ・デバフ → スカウト。生命樹の花も回収。</p><small>成功率・最適編成は実機未計測。</small></article>'+
 '<details><summary>出典</summary><p>GameWith 575825・576367・591666／Game8 841034・850724・851134／hyperWiki sk79・mn105／ゲームコンダクター oyakatakidzuchi（2026-12-10照合）</p></details></section>';
 const m=document.getElementById('menu20');if(m&&!m.open)m.showModal();body.scrollTop=0;return true;
}
load20();
window.PlannerTest=""")
s=s.replace('</style>','.scoutGuide3308 .scoutRow3308{padding:6px 0;border-bottom:1px solid var(--line);min-width:0}.scoutGuide3308 .grow{min-width:0;overflow-wrap:anywhere}</style>',1)
with tempfile.TemporaryDirectory() as d:
 for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
  if script.strip():
   js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
   subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.108 scout guide; syntax OK')
