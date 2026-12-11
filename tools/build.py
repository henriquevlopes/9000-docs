import markdown, re, os, html, sys
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')
OUT=sys.argv[1]
CRUSHER='https://henriquevlopes.github.io/polygon-crusher-9000-docs/'
TOOLS='https://henriquevlopes.github.io/tools9000-docs/'
PAGES=[
 dict(slug='gradient9000',name='Gradient9000',app='Substance 3D Painter',tag='Drag on your model, get a gradient. Aim lights the same way.',md='gradient9000-docs.md',buy='https://hlopes9000.gumroad.com/l/gradient9000',
      tabs=[('start','Get started',[1,2]),('gradient','Gradient tool',[3,4]),('light','Light tool',[5]),('tips','Tips',[6,7]),('faq','FAQ & help',[8,9])]),
 dict(slug='hipoly9000',name='HiPoly9000',app='3ds Max · Maya',tag='Blockout in, bake-ready high-poly out. One button: CHONK IT.',md='hipoly9000-docs.md',buy='https://hlopes9000.gumroad.com/l/hipoly9000',
      tabs=[('max','3ds Max',[1,2,3,4,5]),('maya','Maya',[6,7,8,9]),('faq','FAQ & help',[10,11])]),
 dict(slug='copypaste9000',name='Copy Paste 9000',app='3ds Max · Maya · Blender',tag='Copy in one app, paste in another. Nothing lost on the way.',md='copypaste9000-docs.md',buy='https://hlopes9000.gumroad.com/l/ghswd',
      tabs=[('start','Get started',[1,2]),('settings','Settings',[3,4,5]),('faq','Tips & FAQ',[6,7,8])]),
 dict(slug='viewslammer9000',name='View Slammer 9000',app='3ds Max',tag='Orbit, tap Alt, slam to the nearest view.',md='viewslammer9000-docs.md',buy='https://hlopes9000.gumroad.com/l/view-slammer-9000',
      tabs=[('start','Get started',[1]),('use','How to use',[2,3,4]),('faq','FAQ & help',[5,6,7])]),
]
KEYS=r'(Ctrl\+Shift\+[CV]|Ctrl\+A|Alt \+ middle-click|Alt \+ drag|Esc|F11|Alt|N|Enter)'
def kbd(h):
    # only inside <strong>…</strong> that is exactly a key name
    def rep(m):
        t=m.group(1)
        if re.fullmatch(r'(Ctrl\+Shift\+[CV]|Ctrl\+A|Esc|F11|Alt|N|Enter)',t):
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
JS=open(os.path.join(os.path.dirname(__file__),'tabs.js')).read()
NAV=[('index','Home','./')]+[(p['slug'],p['name'],p['slug']+'.html') for p in PAGES]+[('crusher','Polygon Crusher 9000',CRUSHER),('tools','Tools9000',TOOLS)]
def shell(cur,title,desc,body):
    nav=''.join(f'<a href="{u}"{" aria-current=page" if s==cur else ""}>{html.escape(n)}</a>' for s,n,u in NAV)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><style>{CSS}</style></head>
<body><header class="top"><a class="logo" href="./">9000<b>//</b>DOCS</a><nav class="nav">{nav}</nav></header>
{body}<footer class="foot">Made by Henrique Lopes · the 9000 tools for Blender, 3ds Max, Maya and Painter</footer><script>{JS}</script></body></html>'''
cards=''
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
    tabbar=''.join(f'<button role="tab" id="t-{k}" aria-controls="p-{k}" data-tab="{k}">{html.escape(lbl)}</button>' for k,lbl,_ in p['tabs'])
    panels=''
    for i,(k,lbl,nums) in enumerate(p['tabs']):
        toc=''.join(f'<a href="#{k}-{n}">{html.escape(sec[n][0])}</a>' for n in nums) if len(nums)>1 else ''
        body=''.join(f'<section id="{k}-{n}"><h2>{html.escape(sec[n][0])}</h2>{sec[n][1]}</section>' for n in nums)
        nxt=f'<button class="next" data-goto="{p["tabs"][i+1][0]}">Next: {html.escape(p["tabs"][i+1][1])} →</button>' if i+1<len(p['tabs']) else ''
        panels+=f'<div class="panel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" data-panel="{k}">{("<nav class=toc><b>On this tab</b>"+toc+"</nav>") if toc else ""}<div class="content">{body}{nxt}</div></div>'
    hero=f'''<div class="hero"><div class="hero-in"><p class="app">{html.escape(p["app"])}</p><h1>{html.escape(p["name"])}</h1><p class="lead">{html.escape(p["tag"])}</p>
<div class="meta"><span class="ver">{html.escape(ver)}</span><a class="buy" href="{p["buy"]}">Get it on Gumroad →</a></div><div class="intro">{kbd(intro)}</div></div></div>'''
    body=hero+f'<div class="tabs" role="tablist">{tabbar}</div><main class="wrap">{panels}</main>'
    open(os.path.join(OUT,p['slug']+'.html'),'w').write(shell(p['slug'],p['name']+' manual',p['tag'],body))
    cards+=f'<a class="card" href="{p["slug"]}.html"><span class="app">{html.escape(p["app"])}</span><b>{html.escape(p["name"])}</b><span>{html.escape(p["tag"])}</span></a>'
cards+=f'<a class="card" href="{CRUSHER}"><span class="app">Blender</span><b>Polygon Crusher 9000</b><span>Decimate and quad remesh. Full manual on its own site ↗</span></a>'
cards+=f'<a class="card" href="{TOOLS}"><span class="app">3ds Max</span><b>Tools9000</b><span>Modelling toolkit. Full manual on its own site ↗</span></a>'
idx=f'<div class="hero"><div class="hero-in"><p class="app">Manuals</p><h1>9000 Manuals</h1><p class="lead">Hello, operator. Pick your tool. Every manual gets you working in minutes.</p></div></div><main class="wrap single"><div class="cards">{cards}</div></main>'
open(os.path.join(OUT,'index.html'),'w').write(shell('index','9000 Manuals','Manuals for the 9000 tools',idx))
print('ok')
