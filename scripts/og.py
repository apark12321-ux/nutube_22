# 글과 도구의 대표 이미지(public/og/*.png) 생성. 새 글을 추가한 뒤 실행.
import glob,os,re,html
from playwright.sync_api import sync_playwright
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(root+'/public/og',exist_ok=True)
C={'start':'시작','grow':'성장','money':'수익','pro':'권리와 보안'}
J=[('home','유튜브 채널 운영 기준과 무료 도구','너튜브')]
for f in sorted(glob.glob(root+'/content/*.md')):
    t=open(f,encoding='utf8').read();J.append((os.path.basename(f)[:-3],re.search(r'^title: (.*)',t,re.M)[1],C[re.search(r'^cat: (.*)',t,re.M)[1]]))
for k,n in re.findall(r"\{key:'([\w-]+)',name:'([^']+)'",open(root+'/scripts/tools.mjs',encoding='utf8').read()):J.append((k,n,'무료 도구'))
logo=open(root+'/public/nutube-logo.svg',encoding='utf8').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'));g=b.new_page(viewport={'width':1200,'height':630})
    for k,t,c in J:
        a,_,z=t.partition(': ')
        g.set_content(f"<style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;padding:76px 84px;background:#f5f7f9;font-family:'Noto Sans CJK KR';color:#1b2430;display:flex;flex-direction:column;word-break:keep-all}}.c{{font-size:32px;color:#c3122f;font-weight:700}}h1{{font-size:68px;line-height:1.32;letter-spacing:-.03em;margin-top:22px;text-wrap:balance}}p{{font-size:36px;line-height:1.5;color:#4b5665;margin-top:22px}}.l{{margin-top:auto;display:flex;align-items:center;gap:16px;font-size:34px;font-weight:700}}.l svg{{width:62px;height:62px}}</style><div class=c>{c}</div><h1>{html.escape(a)}</h1><p>{html.escape(z)}</p><div class=l>{logo}너튜브 nutube.kr</div>")
        g.screenshot(path=f'{root}/public/og/{k}.png')
    b.close()
print(len(J))
