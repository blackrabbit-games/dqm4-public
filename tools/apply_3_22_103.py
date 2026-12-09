from pathlib import Path
import re, tempfile, subprocess
p=Path('index.html')
s=p.read_text(encoding='utf-8')
def rep(a,b):
    global s
    assert s.count(a)==1, ('anchor',a,s.count(a))
    s=s.replace(a,b,1)
rep("Ver.3.22.102</title>","Ver.3.22.103</title>")
rep("const VERSION3280='3.22.102';","const VERSION3280='3.22.103';")
rep('<div class="eyebrow">DQM4 / 攻略ナビ · Ver.3.22.97</div>','<div class="eyebrow" id="versionLabel3280">DQM4 / 攻略ナビ</div>')
rep("function versionInit3280(){\n","function versionInit3280(){\n const label=document.getElementById('versionLabel3280');\n if(label)label.textContent='DQM4 / 攻略ナビ · Ver.'+VERSION3280;\n document.title='DQM4 攻略ナビ Ver.'+VERSION3280;\n")
assert re.search(r'<title>[^<]*Ver\.3\.22\.103</title>',s)
assert "const VERSION3280='3.22.103';" in s
assert 'class="eyebrow" id="versionLabel3280"' in s
with tempfile.TemporaryDirectory() as d:
    for i,script in enumerate(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)):
        if script.strip():
            js=Path(d)/('%d.js'%i);js.write_text(script,encoding='utf-8')
            subprocess.run(['node','--check',str(js)],check=True)
p.write_text(s,encoding='utf-8')
print('3.22.103 dynamic version label; syntax OK')
