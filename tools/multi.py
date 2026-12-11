# Manuals with many pages (Polygon Crusher 9000, Tools9000). Run from build.py (exec), shares its helpers.
# Each manual lives in its own folder: <folder>/index.html + one .html per page, images next to them.
import json as _j

def _slug(t): return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')

def _sections(h):
    # wrap each <h2> block in <section id> so the side panel can follow the scroll
    parts=re.split(r'(<h2[^>]*>.*?</h2>)',h,flags=re.S)
    out=parts[0]; subs=[]
    for i in range(1,len(parts),2):
        t=re.sub(r'<[^>]+>','',parts[i]).strip(); sid=_slug(t) or f'part{i}'
        subs.append((sid,t))
        out+=f'<section id="{sid}"><h2>{t}</h2>{parts[i+1]}</section>'
    return out,subs

def _tidy(h):
    h=h.replace('<hr />','')
    h=steps(h) if 'class="steps"' not in h else h
    # admonitions look like the tip boxes
    h=re.sub(r'<div class="admonition (\w+)">\s*<p class="admonition-title">(.*?)</p>',lambda m:f'<div class="tip {m.group(1)}"><p class="tt">{m.group(2)}</p>',h)
    h=re.sub(r'<table>','<div class="tw"><table>',h); h=h.replace('</table>','</table></div>')
    return h

def build_multi(M):
    R='../'; pages=M['pages']; folder=M['folder']
    flat=[(g,sl,t) for g,items in M['groups'] for sl,t in items]
    for i,(g,sl,t) in enumerate(flat):
        title,h,lead=pages[sl]
        h,subs=_sections(_tidy(h))
        side=''
        for gl,items in M['groups']:
            side+=f'<b>{html.escape(gl)}</b>'
            for s2,t2 in items:
                u='./' if s2=='index' else s2+'.html'
                if s2==sl:
                    side+=f'<a class="cur" href="{u}" aria-current="page">{html.escape(t2)}</a>'
                    side+=''.join(f'<a class="sub" href="#{a}">{html.escape(b)}</a>' for a,b in subs)
                else: side+=f'<a href="{u}">{html.escape(t2)}</a>'
        pn=''
        if i>0: s2,t2=flat[i-1][1],flat[i-1][2]; pn+=f'<a class="prev" href="{"./" if s2=="index" else s2+".html"}"><small>Previous</small>{html.escape(t2)}</a>'
        if i<len(flat)-1: s2,t2=flat[i+1][1],flat[i+1][2]; pn+=f'<a class="next" href="{s2}.html"><small>Next</small>{html.escape(t2)}</a>'
        buy=f'<a class="buy" href="{M["buy"]}">Get it on Gumroad →</a>' if M.get('buy') else ''
        help_=f'<div class="help"><b>Stuck?</b>{M["help"]}</div>'
        if sl=='index':
            top=f'<div class="hero"><div class="hero-in"><p class="app">{html.escape(M["app"])}</p><h1>{html.escape(M["name"])}</h1><p class="lead">{html.escape(M["tag"])}</p><div class="meta">{buy}</div></div></div>'
            head=''
        else:
            top=''
            head=f'<p class="crumb"><a href="./">{html.escape(M["name"])}</a> / {html.escape(g)}</p><h1 class="ptitle">{html.escape(title)}</h1>'+(f'<p class="plead">{lead}</p>' if lead else '')
        body=top+f'<main class="wrap{" paged" if not top else ""}"><div class="layout"><nav class="toc multi" aria-label="Pages"><button class="tocbtn" type="button" onclick="this.parentNode.classList.toggle(&quot;open&quot;)">All pages</button><div class="tocd">{side}</div>{help_}</nav><div class="content">{head}{h}<div class="pn">{pn}</div></div></div></main>'
        fn=folder+'/'+('index' if sl=='index' else sl)+'.html'
        OUTPAGES.append((fn,shell(M['cur'],(title+' · ' if sl!='index' else '')+M['name']+' manual',M['tag'],body,R)))
        url=folder+'/'+('' if sl=='index' else sl+'.html')
        txt=lambda x:re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x)).strip()
        SEARCH.append([M['name'],title,url,txt(lead or '')+' '+txt(h)[:300]])
        for a,b in subs:
            m=re.search(rf'<section id="{a}">(.*?)</section>',h,flags=re.S)
            SEARCH.append([M['name'],b+' · '+title,url+'#'+a,txt(m.group(1))[:500] if m else ''])

# ---------- Polygon Crusher 9000 (markdown from the old MkDocs site) ----------
CSRC=os.path.join(SRC,'polygon-crusher-9000')
CNAV=[('Start',[('index','Home','index.md'),('whats-new',"What's New",'whats-new.md'),('installation','Installation','getting-started/installation.md'),('quick-start','Quick Start','getting-started/quick-start.md'),('examples','Examples','examples.md')]),
 ('The Panel',[('panel','The Panel','panel/panel.md'),('clean-up','1. Clean Up','panel/clean-up.md'),('cut','Cut','panel/cut.md'),('fill','Fill','panel/fill.md'),('fix-shape','Fix Shape','panel/fix-shape.md'),('fix-texture','Fix Texture','panel/fix-texture.md'),('reduce','2. Reduce','panel/reduce.md'),('polish','3. Polish','panel/polish.md'),('export','4. Export','panel/export.md'),('options','Options','panel/options.md')]),
 ('Features',[('source-types','Model Types','features/source-types.md'),('remesh','Quadify (Quads)','features/remesh.md'),('quad-density','Quad Density and Flow Guides','features/quad-density.md'),('hard-surface','Hard Surface and Sharps','features/hard-surface.md'),('protect','Protect Areas','features/protect.md'),('bake-maps','Bake Maps','features/bake-maps.md'),('lods','LODs','features/lods.md'),('import-crush','Import and Crush','features/import-crush.md'),('revert','Compare and Revert','features/revert.md'),('carry-over','Rigs, Shape Keys and Vertex Colours','features/carry-over.md')]),
 ('Help',[('limits','Limits','limits.md'),('benchmark','Benchmark','benchmark.md'),('troubleshooting','Troubleshooting','troubleshooting.md')])]
# pages that were removed: their old addresses send you to the page that took over
CMOVED={'target-modes':'reduce.html','show-hard-edges':'hard-surface.html','clean-mesh':'clean-up.html','settings':'reduce.html'}
cpages={}
for g,items in CNAV:
    for sl,t,f in items:
        s=open(os.path.join(CSRC,f)).read()
        m=re.match(r'# (.+)\n',s); title=m.group(1).strip() if m else t
        if m: s=s[m.end():]
        s=re.sub(r'\]\((?:\.\./)*assets/',r'](assets/',s)
        s=re.sub(r'\]\((?:\.\./)*(?:[\w-]+/)*index\.md',r'](./',s)
        s=re.sub(r'\]\((?:\.\./)*(?:[\w-]+/)*([\w-]+)\.md',r'](\1.html',s)
        s=re.sub(r'^---\s*$','',s,flags=re.M)
        h=markdown.markdown(s,extensions=['admonition','pymdownx.details','pymdownx.superfences','attr_list','md_in_html','tables'])
        lead=''
        if sl!='index':
            mm=re.match(r'\s*<p>(.*?)</p>',h,flags=re.S)
            if mm and len(mm.group(1))<400 and '<img' not in mm.group(1): lead=mm.group(1); h=h[mm.end():]
        cpages[sl]=(title if sl!='index' else 'Home',h,lead)
build_multi(dict(folder='polygon-crusher-9000',cur='crusher',name='Polygon Crusher 9000',app='Blender',tag='Make heavy models light: decimate, or rebuild as clean quads.',
    buy='https://hlopes9000.gumroad.com/l/polygon-crusher-9000',help='Message me on <a href="https://hlopes9000.gumroad.com/l/polygon-crusher-9000">Gumroad</a> or reply to your receipt email.',
    groups=[(g,[(a,b) for a,b,c in items]) for g,items in CNAV],pages=cpages))
for _o,_n in CMOVED.items():
    OUTPAGES.append((f'polygon-crusher-9000/{_o}.html',f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{_n}"><meta http-equiv="refresh" content="0; url={_n}"><script>location.replace("{_n}"+location.hash)</script></head><body><p>This page moved to <a href="{_n}">{_n}</a>.</p></body></html>'))

# ---------- Tools9000 (HTML pages from the old static site) ----------
TSRC=os.path.join(SRC,'tools9000')
navjs=open(os.path.join(TSRC,'_nav.js')).read()
TNAV=[]
for gm in re.finditer(r'group: "([^"]+)", items: \[(.*?)\]\}',navjs,flags=re.S):
    TNAV.append((gm.group(1),re.findall(r'\["([^"]+)", "([^"]+)"',gm.group(2))))
tpages={}
for g,items in TNAV:
    for sl,t in items:
        s=open(os.path.join(TSRC,sl+'.html')).read()
        h=re.search(r'<main>(.*)</main>',s,flags=re.S).group(1)
        h=re.sub(r'<div class="crumbs">.*?</div>','',h,flags=re.S)
        title=re.search(r'<h1>(.*?)</h1>',h).group(1); h=re.sub(r'<h1>.*?</h1>','',h,count=1)
        lm=re.search(r'<p class="lead">(.*?)</p>',h,flags=re.S); lead=lm.group(1) if lm else ''
        if lm: h=h.replace(lm.group(0),'',1)
        h=re.sub(r'<div class="gif-todo">.*?</div>','',h,flags=re.S)
        h=h.replace('../img/','img/').replace('../index.html','./').replace('?gifs','')
        h=re.sub(r'<!--.*?-->','',h,flags=re.S)
        tpages[sl]=(title,h,lead)
# Tools9000 home: hero + cards per group, made from each page's one-line summary
th=''
for g,items in TNAV:
    th+=f'<p class="group">{html.escape(g)}</p><div class="cards small">'+''.join(f'<a class="card" href="{sl}.html"><b>{html.escape(t)}</b><span>{tpages[sl][2]}</span></a>' for sl,t in items)+'</div>'
tpages['index']=('Home','<p>Tools9000 is a toolkit of live modelling tools, pie menus, LoopTools, UV and smoothing helpers and a few modifiers. Everything lives where you already work: the right-click menu, the quad menu and a hotkey. Made for 3ds Max 2024 on Windows.</p>'+th,'')
build_multi(dict(folder='tools9000',cur='tools',name='Tools9000',app='3ds Max',tag='Model faster in 3ds Max. Live tools, pies, LoopTools, UV and smoothing helpers.',
    help='Message me on <a href="https://hlopes9000.gumroad.com">Gumroad</a>.',
    groups=[('Start',[('index','Home')])]+TNAV,pages=tpages))
