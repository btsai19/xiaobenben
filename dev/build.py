from playwright.sync_api import sync_playwright
import hashlib,json
s=open('app/index.html',encoding='utf-8').read()
a='https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js';assert a in s
s=s.replace(a,'jspdf.umd.min.js')
a='<title>小本本</title>';assert a in s
s=s.replace(a,a+'''
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="小本本">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#f3f4f8">
<meta name="description" content="A simple expense tracker for your phone — split bills, travel budgets, monthly recaps. 簡單的記帳本。">
<meta property="og:type" content="website">
<meta property="og:site_name" content="小本本">
<meta property="og:title" content="小本本 Xiaobenben · Expense Tracker">
<meta property="og:description" content="Track spending, split bills, plan trip budgets, get monthly recaps. English · 中文 · 한국어 · Español · Français · हिन्दी">
<meta property="og:url" content="https://btsai19.github.io/xiaobenben/">
<meta property="og:image" content="https://btsai19.github.io/xiaobenben/preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">''')
import shutil
for m in ('app','auth','firestore'):
    u=f'https://www.gstatic.com/firebasejs/13.5.1/firebase-{m}-compat.js';assert u in s
    s=s.replace(u,f'firebase-{m}.js');shutil.copy(f'fb/node_modules/firebase/firebase-{m}-compat.js',f'pkg/firebase-{m}.js')
open('pkg/index.html','w',encoding='utf-8').write(s)
json.dump({"name":"小本本","short_name":"小本本","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#4a30c0","theme_color":"#f3f4f8",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icon-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},
 open('pkg/manifest.webmanifest','w',encoding='utf-8'),ensure_ascii=False,indent=1)
ver=hashlib.sha1(s.encode()).hexdigest()[:8]
open('pkg/sw.js','w').write("""const V='xbb-%s',FILES=['./','index.html','jspdf.umd.min.js','firebase-app.js','firebase-auth.js','firebase-firestore.js','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('xbb-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
/* network first so updates arrive, saved copy when offline */
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put(e.request,c))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))))});
"""%ver)
import sys;sys.path.insert(0,'/home/claude')
from iconart import svg as iconsvg
def icon(path,size,pad):
    sc=1.0 if pad>.6 else .8
    g.set_viewport_size({'width':size,'height':size});g.set_content('<body style="margin:0">'+iconsvg(size,sc)+'</body>');g.screenshot(path=path)
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page()
    for n,sz,pad in [('180',180,.66),('192',192,.66),('512',512,.66),('maskable',512,.54)]: icon(f'pkg/icon-{n}.png',sz,pad)
    g2=br.new_page(viewport={'width':1200,'height':630})
    g2.set_content("""<body style="margin:0;width:1200px;height:630px;background:linear-gradient(135deg,#8b6bff,#2a1a8f);color:#fff;font-family:'PingFang TC','Noto Sans CJK TC','Noto Sans TC',sans-serif;display:flex;align-items:center;padding:0 90px;box-sizing:border-box;gap:70px">
<div style="width:330px;height:330px;flex:none;border-radius:74px;overflow:hidden;box-shadow:0 24px 50px #0008">"""+iconsvg(330,1.0)+"""</div>
<div><div style="font-size:120px;font-weight:800;letter-spacing:4px">小本本</div><div style="font-size:42px;margin-top:18px;opacity:.9">簡單的記帳本</div>
<div style="font-size:30px;margin-top:34px;opacity:.7;line-height:1.6">記帳・代墊・拆帳・旅行預算<br>月報與年度回顧</div></div></body>""")
    g2.screenshot(path='pkg/preview.png')
    br.close()
