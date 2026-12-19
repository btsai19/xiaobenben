# 512x512 icon artwork: purple tilted receipt with gold check. `scale` shrinks the receipt inside the same full-bleed background (maskable safe zone)
def _rc(x0,y0,x1,y1,n=9,h=16,r=20):
    w=(x1-x0)/n
    d=f"M{x0} {y0+r}Q{x0} {y0} {x0+r} {y0}L{x1-r} {y0}Q{x1} {y0} {x1} {y0+r}L{x1} {y1-h}"
    for i in range(n): d+=f"L{x1-w*i-w/2:.1f} {y1}L{x1-w*(i+1):.1f} {y1-h}"
    return d+"Z"
def svg(size=512,scale=1.0):
    t=f'translate(256 256) scale({scale}) translate(-256 -256)'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 512 512">
<defs><linearGradient id="db" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b6bff"/><stop offset="1" stop-color="#2a1a8f"/></linearGradient>
<radialGradient id="dl" cx=".8" cy=".1" r=".7"><stop offset="0" stop-color="#ff9ad5" stop-opacity=".6"/><stop offset="1" stop-color="#ff9ad5" stop-opacity="0"/></radialGradient>
<linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a0"/><stop offset=".5" stop-color="#ffc42e"/><stop offset="1" stop-color="#e08a00"/></linearGradient>
<filter id="ds" x="-30%" y="-30%" width="170%" height="180%"><feDropShadow dx="0" dy="22" stdDeviation="18" flood-color="#170a5c" flood-opacity=".55"/></filter></defs>
<rect width="512" height="512" fill="url(#db)"/><rect width="512" height="512" fill="url(#dl)"/>
<g transform="{t}"><g transform="rotate(-10 256 256)"><g filter="url(#ds)"><path d="{_rc(130,66,382,446)}" fill="#fff"/></g>
<rect x="174" y="116" width="164" height="18" rx="9" fill="#5b3fe0"/>
<g fill="#ddd5fb"><rect x="174" y="168" width="104" height="13" rx="6.5"/><rect x="174" y="198" width="132" height="13" rx="6.5"/><rect x="174" y="228" width="84" height="13" rx="6.5"/></g>
<path d="M174 268h164" stroke="#c5b9f5" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>
<rect x="174" y="292" width="60" height="18" rx="9" fill="#5b3fe0"/><rect x="250" y="288" width="88" height="26" rx="13" fill="#5b3fe0"/>
<circle cx="336" cy="372" r="62" fill="url(#dg)"/><circle cx="336" cy="372" r="55" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2.5"/><circle cx="336" cy="372" r="62" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="3"/>
<path d="M311 374l19 19 36-41" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g></g></svg>'''
