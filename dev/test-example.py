from playwright.sync_api import sync_playwright
import subprocess,time
srv=subprocess.Popen(['python3','-m','http.server','8787','--bind','127.0.0.1'],cwd='/home/claude/cl/site',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
 with sync_playwright() as p:
    br=p.chromium.launch()
    c=br.new_context(service_workers='block',locale='zh-TW',viewport={'width':390,'height':844},has_touch=True,is_mobile=True);g=c.new_page()
    g.on('pageerror',lambda e:print('ERR',e.message,(e.stack or '')[:600]))
    g.goto('http://127.0.0.1:8787/');g.wait_for_timeout(5000)
    print(g.evaluate("[!!document.getElementById('main'),!!document.querySelector('nav[aria-label]'),!!document.getElementById('open')]"))
finally: srv.kill()
