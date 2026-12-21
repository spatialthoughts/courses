import sys,os,re,glob,collections
from html.parser import HTMLParser
OLD,NEW=sys.argv[1:3]; V=sys.argv[3] if len(sys.argv)>3 else None
VOID={'img','br','hr','meta','link','input','source','area','base','col','embed','wbr'}
class P(HTMLParser):
    def __init__(s,new):
        super().__init__(convert_charrefs=True); s.new=new; s.on=0; s.skip=0; s.st=[]
        s.ids=[];s.heads=[];s.imgs=[];s.pre=[];s.links=[];s.text=[];s.c=collections.Counter();s.inpre=0;s.h=None;s.frames=[]
    def handle_starttag(s,t,a):
        a=dict(a); cl=a.get('class') or ''
        if t in VOID:
            if s.on and not s.skip and t=='img': s.imgs.append(a.get('src',''))
            return
        start = ('post-content' in cl) if s.new else ('main-container' in cl)
        sk = t in('script','style') or a.get('id') in('header','TOC','comments') or 'anchor' in cl.split() or 'navbar' in cl
        s.st.append((t,start,sk))
        if start: s.on+=1
        if sk: s.skip+=1
        if not s.on or s.skip: return
        s.c[t]+=1
        if a.get('id'): s.ids.append(a['id'])
        if t[0]=='h' and t[1:].isdigit(): s.h=[t,'',a.get('id')]
        if t=='pre': s.inpre+=1; s.pre.append('')
        if t=='a' and a.get('href'): s.links.append(a['href'])
        if t=='iframe': s.frames.append(a.get('src'))
    def handle_endtag(s,t):
        if t in VOID: return
        while s.st:
            x=s.st.pop()
            if x[1]: s.on-=1
            if x[2]: s.skip-=1
            if x[0]=='pre' and s.inpre: s.inpre-=1
            if x[0]==t: break
        if s.h and t==s.h[0]: s.heads.append(tuple(s.h)); s.h=None
    def handle_data(s,d):
        if not s.on or s.skip: return
        if s.h: s.h[1]+=d
        if s.inpre: s.pre[-1]+=d
        else: s.text.append(d)
def parse(p,new):
    x=P(new); x.feed(open(p,encoding='utf8').read()); return x
norm=lambda t: re.sub(r'\W+',' ',t).split()
tot=collections.Counter()
print(f"{'page':46} heads | ids missing | imgs | pre | links | li | table | iframes | text-sim")
for p in sorted(glob.glob(NEW+'/*.html')):
    b=os.path.basename(p)
    if b=='404.html' or (V and b!=V+'.html'): continue
    o,n=parse(f'{OLD}/{b}',False),parse(p,True)
    oid=[i for i in o.ids if not re.match(r'(cb\d|fn)',i)]; miss=[i for i in oid if i not in set(n.ids)]
    co,cn=collections.Counter(norm(' '.join(o.text))),collections.Counter(norm(' '.join(n.text)))
    sim=2*sum((co&cn).values())/max(1,sum(co.values())+sum(cn.values()))
    print(f"{b:46} {len(o.heads)}/{len(n.heads)} | {len(miss)} | {len(o.imgs)}/{len(n.imgs)} | {len(o.pre)}/{len(n.pre)} | {len(o.links)}/{len(n.links)} | {o.c['li']}/{n.c['li']} | {o.c['table']}/{n.c['table']} | {len(o.frames)}/{len(n.frames)} | {sim:.4f}")
    for k,v in dict(heads=len(o.heads),ids=len(oid),miss=len(miss),imgs_o=len(o.imgs),imgs_n=len(n.imgs),pre_o=len(o.pre),pre_n=len(n.pre),links_o=len(o.links),links_n=len(n.links)).items(): tot[k]+=v
    if V:
        C=collections.Counter; d=lambda a,b:list((C(a)-C(b)).items())
        print('MISSING IDS',miss[:60]); print('LOST',dict((co-cn).most_common(40))); print('ADDED',dict((cn-co).most_common(40)))
        print('IMG LOST',[(k[:90],v) for k,v in d(o.imgs,n.imgs)][:10],'ADDED',[(k[:90],v) for k,v in d(n.imgs,o.imgs)][:10])
        print('LINK LOST',d(o.links,n.links)[:12],'\nADDED',d(n.links,o.links)[:12])
        op=[re.sub(r'\s+',' ',x).strip() for x in o.pre];np=[re.sub(r'\s+',' ',x).strip() for x in n.pre]
        print('PRE LOST',[x[:150] for x in op if x not in np][:12]); print('PRE ADDED',[x[:150] for x in np if x not in op][:12])
print(dict(tot))
