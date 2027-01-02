import markdown, re, os, html, sys
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')
OUT=sys.argv[1]
CRUSHER='https://henriquevlopes.github.io/polygon-crusher-9000-docs/'
TOOLS='https://henriquevlopes.github.io/tools9000-docs/'
PAGES=[
 dict(slug='aligner9000',name='Aligner 9000',app='Blender',tag='Line up, space out and flatten vertices, objects and UVs. With Set Origin and Workplane.',md='aligner9000-docs.md',buy='https://hlopes9000.gumroad.com/l/aligner9000',
      groups=[('start','Get started',[1,2]),('tools','The tools',[3,4,5,6,7,8,9]),('faq','FAQ & help',[10,11])]),
 dict(slug='edgeconstraint9000',name='Edge Constraint 9000',app='Blender',tag='Move, tilt and flatten edge loops without wrecking the shape.',md='edgeconstraint9000-docs.md',buy='https://hlopes9000.gumroad.com/l/edgeconstraint9000',
      groups=[('start','Get started',[1,2]),('tools','The tools',[3,4,5,6]),('faq','Tips & FAQ',[7,8,9])]),
 dict(slug='matcap9000',name='MatCap 9000',app='Blender',tag='Make your own matcaps by dragging lights around your model.',md='matcap9000-docs.md',buy='https://superhivemarket.com/products/matcap-9000',
      groups=[('start','Get started',[1,2]),('edit','Edit Mode',[3,4]),('settings','Settings and saving',[5,6,7]),('faq','FAQ & help',[8,9])]),
 dict(slug='crystallizer9000',name='Crystallizer 9000',app='Blender',tag='Turn plain boxes into stylized crystals.',md='crystallizer9000-docs.md',buy='https://hlopes9000.gumroad.com/l/crystallizer9000',
      groups=[('start','Get started',[1,2]),('panel','Using the panel',[3,4,5,6,7,8]),('faq','FAQ & help',[9,10])]),
 dict(slug='gradient9000',name='Gradient9000',app='Substance 3D Painter',tag='Drag on your model, get a gradient. Or drop colour points and let them blend.',md='gradient9000-docs.md',buy='https://hlopes9000.gumroad.com/l/gradient9000',
      groups=[('start','Get started',[1,2,3]),('gradient','Gradient tool',[4,5,6]),('multipoint','Multi-point',[7]),('tips','Good to know',[8,9,10]),('faq','FAQ & help',[11,12])]),
 dict(slug='light9000',name='Light9000',app='Substance 3D Painter',tag='Click on your model, get a light. Painted right into the texture.',md='light9000-docs.md',buy='https://hlopes9000.gumroad.com/l/light9000',
      groups=[('start','Get started',[1,2]),('lights','The lights',[3,4,5,6,7,8]),('faq','FAQ & help',[9,10,11])]),
 dict(slug='bakefix9000',name='BakeFix 9000',app='Substance 3D Painter',tag='Healing, Clone and Content-Aware for your baked maps. And Move Apart for the bake.',md='bakefix9000-docs.md',buy='https://hlopes9000.gumroad.com/l/bakefix9000',
      groups=[('start','Get started',[1,2]),('tools','The tools',[3,4,5,6]),('tips','Good to know',[7,8,9]),('faq','FAQ & help',[10,11])]),
 dict(slug='anchormanager9000',name='Anchor Manager 9000',app='Substance 3D Painter',tag='Every anchor point in one panel. Broken links fixed in a couple of clicks.',md='anchormanager9000-docs.md',buy='https://hlopes9000.gumroad.com/l/anchormanager9000',
      groups=[('start','Get started',[1,2]),('panel','Using the panel',[3,4,5,6,7,8]),('faq','FAQ & help',[9,10,11])]),
 dict(slug='exporter9000',name='Exporter9000',app='Substance 3D Painter',tag='One project, every skin. Export all your variants in one click.',md='exporter9000-docs.md',buy='https://hlopes9000.gumroad.com/l/zitlrs',
      groups=[('start','Get started',[1,2]),('panel','Using the panel',[3,4,5,6,7]),('faq','FAQ & help',[8,9,10])]),
 dict(slug='laghunter9000',name='Lag Hunter 9000',app='Substance 3D Painter',tag='Free. Stops Painter freezing when you hover over the model.',md='laghunter9000-docs.md',buy='https://hlopes9000.gumroad.com/l/laghunter9000',
      groups=[('start','Get started',[1,2]),('why','How it works',[3]),('faq','FAQ & help',[4,5,6])]),
 dict(slug='hipoly9000',name='HiPoly9000',app='3ds Max · Maya',tag='Blockout in, bake-ready high-poly out. One button: CHONK IT.',md='hipoly9000-docs.md',buy='https://hlopes9000.gumroad.com/l/hipoly9000',
      groups=[('max','3ds Max',[1,2,3,4,5,6]),('maya','Maya',[7,8,9,10]),('faq','FAQ & help',[11,12])]),
 dict(slug='copypaste9000',name='Copy Paste 9000',app='3ds Max · Maya · Blender',tag='Copy in one app, paste in another. Nothing lost on the way.',md='copypaste9000-docs.md',buy='https://hlopes9000.gumroad.com/l/ghswd',
      groups=[('start','Get started',[1,2]),('settings','Settings',[3,4,5]),('faq','Tips & FAQ',[6,7,8])]),
 dict(slug='viewslammer9000',name='View Slammer 9000',app='3ds Max',tag='Orbit, tap Alt, slam to the nearest view.',md='viewslammer9000-docs.md',buy='https://hlopes9000.gumroad.com/l/view-slammer-9000',
      groups=[('start','Get started',[1]),('use','How to use',[2,3,4]),('faq','FAQ & help',[5,6,7])]),
 dict(slug='inset9000',name='Inset9000',app='3ds Max',tag='A clean inset: corners merge instead of crossing.',md='inset9000-docs.md',buy='https://hlopes9000.gumroad.com/l/inset9000',
      groups=[('start','Get started',[1,2]),('use','How to use',[3,4,5]),('faq','FAQ & help',[6])]),
]
def shop(p): return 'Superhive' if 'superhivemarket.com' in p['buy'] else 'Gumroad'
KEYS=r'(Ctrl\+Shift\+[CV]|Ctrl\+A|Alt \+ middle-click|Alt \+ drag|Esc|F11|Alt|N|Enter)'
def kbd(h):
    # only inside <strong>…</strong> that is exactly a key name
    def rep(m):
        t=m.group(1)
        if re.fullmatch(r'(Ctrl\+Shift\+[CV]|Ctrl\+A|Ctrl\+Z|Esc|F11|Alt|N|Enter)',t):
            return '<kbd>'+'</kbd>+<kbd>'.join(t.split('+'))+'</kbd>'
        if t in ('Alt + drag','Alt + middle-click'):
            a,b=t.split(' + '); return f'<kbd>{a}</kbd> + {b}'
        if t in ('Alt first',): return '<kbd>Alt</kbd> first'
        return m.group(0)
    return re.sub(r'<strong>([^<]{1,22})</strong>',rep,h)
def faq(h):
    def rep(m):
        q,a=m.group(1),m.group(2)
        return f'<details><summary>{q}</summary><div>{a}</div></details>'
    return re.sub(r'<p><strong>([^<]*\?|[^<]*\.)</strong><br />\n(.*?)</p>',rep,h,flags=re.S)
def callouts(h):
    # paragraphs that start with a bold question/hint become tip boxes
    return re.sub(r'<p><strong>((?:No buttons\?|No shelf tab\?|Windows blocked the files\?|Check it worked:|Manual install:|Normal orbit still works:|Needs baked mesh maps\.|Bonus: clean OBJ bakes\.|No admin rights needed\.)[^<]*)</strong>(.*?)</p>',
                  r'<div class="tip"><p><strong>\1</strong>\2</p></div>',h,flags=re.S)
def defs(h):
    # a <ul> whose items all start with <strong>X</strong>: or (…): becomes a definition grid
    def rep(m):
        body=m.group(1)
        items=re.findall(r'<li>(.*?)</li>',body,flags=re.S)
        if len(items)<2: return m.group(0)
        rows=[]
        for it in items:
            mm=re.match(r'\s*<strong>(.*?)</strong>(\s*\([^)]*\))?:\s*(.*)',it,flags=re.S)
            if not mm: return m.group(0)
            rows.append(f'<div class="dt">{mm.group(1)}{("<span>"+mm.group(2).strip()+"</span>") if mm.group(2) else ""}</div><div class="dd">{mm.group(3)}</div>')
        return '<div class="defs">'+''.join(rows)+'</div>'
    return re.sub(r'<ul>\n(.*?)</ul>',rep,h,flags=re.S)
def steps(h): return h.replace('<ol>','<ol class="steps">')
CSS=open(os.path.join(os.path.dirname(__file__),'style.css')).read()
JS=open(os.path.join(os.path.dirname(__file__),'nav.js')).read()
NAV=[('index','Home','./')]+[(p['slug'],p['name'],p['slug']+'.html') for p in PAGES]+[('crusher','Polygon Crusher 9000','polygon-crusher-9000/'),('tools','Tools9000','tools9000/')]
def shell(cur,title,desc,body,R=''):
    nav=''.join(f'<a href="{(R+u) if not u.startswith("http") else u}"{" aria-current=page" if s==cur else ""}>{html.escape(n)}</a>' for s,n,u in NAV)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><script>try{{var t=localStorage.getItem('t9-theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link rel="icon" href="{R}favicon.svg" type="image/svg+xml"><link rel="icon" href="{R}favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{R}apple-touch-icon.png"><meta name="theme-color" content="#1b1a18"><meta name="description" content="{html.escape(desc)}"><style>{CSS}</style></head>
<body><header class="top"><a class="logo" href="{R}./">9000<b>//</b>DOCS</a><nav class="nav">{nav}</nav><div class="search"><input id="q" type="search" placeholder="Search manuals…" aria-label="Search manuals" autocomplete="off"><div id="qr" hidden></div></div><button class="theme" type="button" aria-label="Dark or light mode" title="Dark / light mode"><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></header>
{body}<footer class="foot">Made by Henrique Lopes · the 9000 tools for Blender, 3ds Max, Maya and Painter</footer><script>window.BASE='{R}';window.IDX=__IDX__;{JS}</script></body></html>'''
cards=''
SEARCH=[]
OUTPAGES=[]
for p in PAGES:
    s=open(os.path.join(SRC,p['md'])).read()
    s=re.sub(r"(\*\*[^*\n]+[?.]\*\*)\n(?=[A-Z])",r"\1  \n",s)
    s=re.sub(r"^(\*\*[^*\n]+\*\*)\n(?=(\d\. |- ))",r"\1\n\n",s,flags=re.M)
    s=re.sub(r"^## (3ds Max|Maya)\n",'',s,flags=re.M)
    s=re.sub(r"^Jump to:.*\n",'',s,flags=re.M)
    s=s.replace('\n---\n','\n')
    lines=s.split('\n'); intro_end=next(i for i,l in enumerate(lines) if l.startswith('## '))
    intro=markdown.markdown('\n'.join(lines[1:intro_end]))
    ver=re.search(r'<p><em>(.*?)</em></p>',intro); ver=ver.group(1) if ver else ''
    intro=re.sub(r'<p><em>.*?</em></p>\s*','',intro,count=1)
    sec={}
    for chunk in re.split(r'(?m)^## ',('\n'.join(lines[intro_end:])))[1:]:
        head,body=chunk.split('\n',1)
        n=int(re.match(r'(\d+)\.',head).group(1)); title=re.sub(r'^\d+\.\s*','',head)
        h=markdown.markdown(body)
        h=callouts(faq(defs(steps(kbd(h)))))
        sec[n]=(title,h)
        SEARCH.append([p['name'],title,p['slug']+'.html#s'+str(n),re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h))[:600]])
    side=''
    body=''
    for k,lbl,nums in p['groups']:
        side+=f'<b>{html.escape(lbl)}</b>'+''.join(f'<a href="#s{n}">{html.escape(sec[n][0])}</a>' for n in nums)
        body+=f'<p class="group" id="{k}">{html.escape(lbl)}</p>'+''.join(f'<section id="s{n}"><h2>{html.escape(sec[n][0])}</h2>{sec[n][1]}</section>' for n in nums)
    hero=f'''<div class="hero"><div class="hero-in"><p class="app">{html.escape(p["app"])}</p><h1>{html.escape(p["name"])}</h1><p class="lead">{html.escape(p["tag"])}</p>
<div class="meta"><span class="ver">{html.escape(ver)}</span><a class="buy" href="{p["buy"]}">Get it on {shop(p)} →</a></div><div class="intro">{kbd(intro)}</div></div></div>'''
    body=hero+f'<main class="wrap"><div class="layout"><nav class="toc" aria-label="Sections">{side}<div class="help"><b>Stuck?</b>Message me on <a href="{p['buy']}">{shop(p)}</a> or reply to your receipt email.</div></nav><div class="content">{body}</div></div></main>'
    OUTPAGES.append((p['slug']+'.html',shell(p['slug'],p['name']+' manual',p['tag'],body)))
# home page: one block per software; a tool for several apps shows in each
info={pp['slug']:(pp['name'],pp['tag'],pp['slug']+'.html') for pp in PAGES}
info['crusher']=('Polygon Crusher 9000','Decimate or quad remesh heavy models. Scans, AI, CAD, characters.','polygon-crusher-9000/')
info['tools']=('Tools9000','Live modelling tools, pie menus, LoopTools, UV and smoothing helpers.','tools9000/')
import re as _re
def _path(f): return _re.search(r'<path d="([^"]+)"',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'icons',f)).read()).group(1)
ICON={
 'blender':('Blender',f'<svg viewBox="0 0 24 24"><path fill="currentColor" d="{_path("blender.svg")}"/></svg>'),
 'maya':('Maya',f'<svg viewBox="0 0 24 24"><path fill="currentColor" d="{_path("maya.svg")}"/></svg>'),
 'max':('3ds Max','<svg viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="21" height="21" rx="4" fill="none" stroke="currentColor" stroke-width="2.2"/><text x="12" y="15.8" text-anchor="middle" font-family="ui-monospace,Menlo,Consolas,monospace" font-weight="700" font-size="9" fill="currentColor">3ds</text></svg>'),
 'painter':('Substance 3D Painter','<svg viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="21" height="21" rx="4" fill="none" stroke="currentColor" stroke-width="2.2"/><text x="12" y="16.3" text-anchor="middle" font-family="ui-monospace,Menlo,Consolas,monospace" font-weight="700" font-size="11" fill="currentColor">Pt</text></svg>'),
}
APPS={'aligner9000':['blender'],'edgeconstraint9000':['blender'],'matcap9000':['blender'],'crystallizer9000':['blender'],'crusher':['blender'],'copypaste9000':['max','maya','blender'],'hipoly9000':['max','maya'],'viewslammer9000':['max'],'inset9000':['max'],'tools':['max'],'gradient9000':['painter'],'light9000':['painter'],'bakefix9000':['painter'],'anchormanager9000':['painter'],'exporter9000':['painter'],'laghunter9000':['painter']}
def icons(x): return '<span class="icons">'+''.join(f'<span class="ic" title="{ICON[a][0]}" aria-label="{ICON[a][0]}">{ICON[a][1]}</span>' for a in APPS[x])+'</span>'
SOFT=[('Blender',['crusher','edgeconstraint9000','aligner9000','matcap9000','crystallizer9000','copypaste9000']),('3ds Max',['hipoly9000','inset9000','viewslammer9000','copypaste9000','tools']),('Maya',['hipoly9000','copypaste9000']),('Substance 3D Painter',['gradient9000','light9000','bakefix9000','anchormanager9000','exporter9000','laghunter9000'])]
blocks=''
for app,slugs in SOFT:
    cs=''.join(f'<a class="card" href="{info[x][2]}">{icons(x)}<b>{html.escape(info[x][0])}</b><span>{html.escape(info[x][1])}</span></a>' for x in slugs)
    blocks+=f'<p class="group">{html.escape(app)}</p><div class="cards">{cs}</div>'
idx=f'<div class="hero"><div class="hero-in"><p class="app">Manuals</p><h1>9000 Manuals</h1><p class="lead">Hello, operator. Pick your software, then your tool. Every manual gets you working in minutes.</p></div></div><main class="wrap single">{blocks}</main>'
OUTPAGES.append(('index.html',shell('index','9000 Manuals','Manuals for the 9000 tools',idx)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'multi.py')).read())
import json as _json
_idx=_json.dumps(SEARCH,ensure_ascii=False).replace('</','<\\/')
for fn,doc in OUTPAGES:
    os.makedirs(os.path.dirname(os.path.join(OUT,fn)) or '.',exist_ok=True); open(os.path.join(OUT,fn),'w').write(doc.replace('__IDX__',_idx))
print('ok')
