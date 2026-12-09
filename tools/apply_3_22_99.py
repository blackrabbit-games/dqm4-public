#!/usr/bin/env python3
from pathlib import Path
import re, subprocess, tempfile
p=Path("index.html")
s=p.read_text(encoding="utf-8")
def rep(a,b):
    global s
    if s.count(a)!=1: raise RuntimeError("Unexpected anchor: "+a[:100])
    s=s.replace(a,b,1)
rep("const VERSION3280='3.22.98';","const VERSION3280='3.22.99';")
rep("Ver.3.22.98</title>","Ver.3.22.99</title>")
start=s.index("function it3297DirectHTML(id,n){")
end=s.index("\nfunction it3291Routes(id,stock){",start)
s=s[:start]+r"""
/* Ver.3.22.99: direct alternative preview and registration share one selected pair.
   The full allocation plan remains independent and is never silently replaced. */
const it3299DirectSelection=new Map();
function it3299DirectValue(id,row){return id+'|'+row.pair.parents.join(',');}
function it3299DirectConditional(id,row){return afConditional3273(row)||(M[id]?.r==='X'&&stage30()<3);}
function it3299DirectPreview(id,row){
 if(!row)return '<small class="warn">親の所持条件が変わりました。</small>';
 const parents=row.pair.parents,counts=Object.create(null);
 for(const p of parents)counts[p]=(counts[p]||0)+1;
 const cards=parents.map(p=>it3291Card(p,'held','✓ 所持・使用素材',null,counts[p]>1?'同種2体を使用':''));
 const high=[...new Set(parents)].filter(p=>M[p]&&'CBASX'.includes(M[p].r));
 return '<div data-it3299-pair="'+esc(it3299DirectValue(id,row))+'">'+it3291Fork(cards)+
 (high.length?'<small class="routeHigh3290">高ランク素材を消費：'+high.map(p=>esc(sixName3272(p))+'（'+esc(M[p].r)+'）×'+counts[p]).join('、')+'</small>':'')+
 (it3299DirectConditional(id,row)?'<small class="warn">配合条件を確認'+(row.req?'（＋'+esc(String(row.req))+'）':'')+'</small>':'')+'</div>';
}
function it3299DirectChange(select){
 const panel=select.closest('[data-it3297-direct]');if(!panel)return false;
 const id=panel.dataset.it3297Direct;
 const row=it3297Direct(id).find(r=>it3299DirectValue(id,r)===select.value);
 const preview=panel.querySelector('[data-it3299-preview]'),label=panel.querySelector('[data-it3299-label]'),button=panel.querySelector('[data-it3299-register]');
 if(!preview||!label||!button)return false;
 if(row){it3299DirectSelection.set(panel.dataset.it3299Key,select.value);
  label.textContent=it3299DirectConditional(id,row)?'条件付き配合（単体）':'今すぐ配合可（単体）';}
 else label.textContent='配合条件を再確認';
 preview.innerHTML=it3299DirectPreview(id,row);
 button.disabled=!row||!!atlasFusionBlock3267();
 return !!row;
}
function it3297DirectHTML(id,n){
 const rows=it3297Direct(id);
 if(!rows.length)return '';
 const kind=it3297DirectKind(id);
 const planned=n?.children?.length===2&&n.children.every(c=>!c.children.length)?realFusionKey3264(n.children.map(c=>c.id)):'';
 if(planned&&rows.some(r=>realFusionKey3264(r.pair.parents)===planned&&(kind!=='ready'||!afConditional3273(r))))return '';
 const choices=rows.slice(0,5),key=n.key||id;
 const current=choices.find(r=>it3299DirectValue(id,r)===it3299DirectSelection.get(key))||choices[0];
 const value=it3299DirectValue(id,current),label=it3299DirectConditional(id,current)?'条件付き配合':'今すぐ配合可';
 const options=choices.map(r=>'<option value="'+esc(it3299DirectValue(id,r))+'" '+(it3299DirectValue(id,r)===value?'selected':'')+'>'+esc(r.pair.parents.map(sixName3272).join(' ＋ ')+(it3299DirectConditional(id,r)?'（条件確認）':''))+'</option>').join('');
 return '<div class="routeNext3278" data-it3297-direct="'+esc(id)+'" data-it3299-key="'+esc(key)+'"><b data-it3299-label>'+label+'（単体）</b><small>別経路：全体の素材割当には未反映</small><select data-route-select3279 aria-label="今すぐ配合する親" onchange="it3299DirectChange(this)">'+options+'</select><div data-it3299-preview aria-live="polite">'+it3299DirectPreview(id,current)+'</div><button type="button" class="primary routeStep3278" data-it3299-register onclick="routeRegisterSelected3279(this)">配合登録：'+esc(sixName3272(id))+'</button></div>';
}
""" + s[end:]
rep("""let h='<div class="it3291graph" data-it3291-route-id="'+esc(n.id)+'">'+it3297DirectHTML(n.id,n)+it3291Fork(cards);""",
"""const alternate=it3297DirectHTML(n.id,n);
 let h='<div class="it3291graph" data-it3291-route-id="'+esc(n.id)+'">'+alternate+(alternate?'<details data-it3299-plan class="it3299plan"><summary>全体の計画経路（別表示）</summary>':'')+it3291Fork(cards);""")
rep("return h+'</div>';\\n".replace("\\n","\n")+"}\nfunction it3291CloseChildren(el){",
    "return h+(alternate?'</details>':'')+'</div>';\n}\nfunction it3291CloseChildren(el){")
rep("const graph=button.closest('.it3291graph');if(!graph)return false;",
    "const graph=button.closest('.it3291fork')?.parentElement;if(!graph||!graph.matches('.it3291graph,[data-it3299-plan]'))return false;")
rep("</style>","""\n.it3299plan{margin-top:8px;border:1px solid #31435b;border-radius:10px;padding:8px}
.it3299plan>summary{cursor:pointer;color:#a8c9e1;font-size:.85rem;font-weight:600}
.it3299plan[open]>summary{margin-bottom:10px}
[data-it3299-preview]{margin-top:8px}
</style>""") if s.count("</style>")==1 else None
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if not script.strip(): continue
        js=Path(d)/("%d.js"%i);js.write_text(script,encoding="utf-8")
        subprocess.run(["node","--check",str(js)],check=True)
p.write_text(s,encoding="utf-8")
print("3.22.99 direct pair preview patch applied; syntax OK.")
