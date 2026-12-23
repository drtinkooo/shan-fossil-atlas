"""Build index.html from src/content.py, src/template.html and src/data/.

Run from anywhere:  python src/build.py   (Python 3.9+, no packages needed)
The build stops with an error if a reference, image or DOI record is missing.
"""
import json,sys,re,os,html
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE)+'/'
sys.path.insert(0,HERE); import content as d
sys.stdout.reconfigure(encoding='utf-8')
L=lambda f:json.load(open(HERE+'/data/'+f,encoding='utf-8'))
meta=L('doi_metadata.json')
clean=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',re.sub(r'\s*\n\s*','',s or '') if '<i>' not in (s or '') else (s or '')))).strip()
FIX={'10.1666/0022-3360(2001)075<0758:mprcfl>2.0.co;2':'Middle Permian rugose corals from Laibin, Guangxi, South China','10.1666/0022-3360(2003)077<1040:mdebft>2.0.co;2':'Middle Devonian (Eifelian) brachiopods from the southern Kitakami Mountains, northeast Japan','10.1111/j.1475-4983.2005.00506.x':'Silicified rhynchonelliform brachiopods from the Kuniutan Formation (Darriwilian: Middle Ordovician), Guiyang, South China','10.1111/j.1475-4983.2005.00469.x':'Reedocalymenine trilobites from the Ordovician of central and eastern Asia, and a review of species assigned to Neseuretus','10.1007/bf02857047':'Furongian trilobites from the Asioptychaspis and Quadraticephalus zones of the Hwajeol Formation, Taebaeksan Basin, Korea','10.1016/s0016-6995(97)80017-4':'A new Hirnantia fauna from Thailand and the biogeography of the latest Ordovician of south-east Asia','10.1666/10-034.1':'Dikelocephalid trilobites from the Eosaukia fauna (Upper Furongian) of the Taebaek Group, Korea','10.4202/app.2009.0113':'First report on the occurrence of Neseuretinus and Ovalocephalus trilobites in the Middle Ordovician of Iran','10.18814/epiiugs/2004/v27i4/006':'Paleogeographic implications of the Shanita-Hemigordius fauna (Permian foraminifer) in the reconstruction of Permian Tethys'}
AU={'10.1016/s0920-5446(00)80013-8':'Khuc, V.','10.1111/j.1475-4983.2005.00506.x':'Rong Jia-yu, Harper, D.A.T., Zhan Ren-bin, Huang You-zhuang & Cheng Jin-hui','10.4202/app.2009.0113':'Ghobadi Pour, M. & Popov, L.E.','10.1016/0743-9547(94)00033-b':'Aye Ko Aung','10.1080/03115518.2013.770212':'Aye Ko Aung, Ng, T.F., Kyaw Kyaw Nyein & Myo Htut Zin','10.1127/njgpa/233/2004/351':'Khaing Khaing San, Yan, J., Schröder, S., Feng, Q., Ingavat-Helmcke, R. & Helmcke, D.'}
SH={'10.1111/j.1475-4983.2005.00506.x':'Rong et al.','10.4202/app.2009.0113':'Ghobadi Pour & Popov','10.1016/0743-9547(94)00033-b':'Aye Ko Aung','10.1016/s0920-5446(00)80013-8':'Khuc','10.1080/03115518.2013.770212':'Aye Ko Aung et al.','10.1127/njgpa/233/2004/351':'Khaing Khaing San et al.'}
def cite(doi):
    m=meta[doi]; assert m['handle']==1 and isinstance(m['meta'],dict),doi; m=m['meta']
    A=[]
    for a in m['authors']:
        f,_,g=a.partition(', '); f=f.title() if f.isupper() else f; f=re.sub(r'\s+',' ',f)
        ini='.'.join(p[0].upper() for p in re.split(r'[\s.-]+',g) if p); A.append(f+(', '+ini+'.' if ini else ''))
    au=AU.get(doi) or (A[0] if len(A)==1 else ', '.join(A[:-1])+' & '+A[-1])
    fam=[re.sub(r'\s+',' ',a.partition(', ')[0]) for a in m['authors']]; fam=[f.title() if f.isupper() else f for f in fam]
    sh=SH.get(doi) or (fam[0] if len(fam)==1 else fam[0]+' & '+fam[1] if len(fam)==2 else fam[0]+' et al.')
    t=re.sub(r' +,',',',FIX.get(doi) or clean(m['title'])).replace('Rugososchwagerina','Rugososchwagerina'); v=m['vol'] or ''; v+=f"({m['iss']})" if m['iss'] and m['vol'] else (m['iss'] or '')
    pg=(m['page'] or '').replace('-','–')
    return f"{au} ({m['year']}). {t}. {clean(m['journal'])}{' '+v if v else ''}{': '+pg if pg else ''}.", f"{sh} ({m['year']})"
src=[]
for k,c,doi,lic,use,f in d.OA:
    assert meta[doi]['handle']==1,doi
    a=c.split(' (')[0]; y=re.search(r'\((\d{4})\)',c).group(1); fam=re.split(r',| &',a)[0]
    short={'cocks1998':'Cocks & Zhan (1998)','anderson1969':'Anderson, Boucot & Johnson (1969)','thein1973':'Myint Lwin Thein (1973)','aung2011':'Aye Ko Aung & Kyaw Min (2011)','zaw2024':'Aung Myo Zaw & Aye Ko Aung (2024)','aungzaw2026':'Aung Myo Zaw (2026)'}.get(k,f'{fam} et al. ({y})')
    src.append(dict(k=k,type='oa',cit=c,doi=doi,lic=lic if lic.endswith('.') else lic+'.',use=use,short=short))
for k,c,u,l in d.EXTRA:
    y=re.search(r'\((\d{4})\)',c); src.append(dict(k=k,type='ext',cit=c,url=u,lic=l,short={'pbdb':'The Paleobiology Database','gbif':'Natural History Museum records, GBIF','zhangdata':'Zhang et al. (2020), species table, Dryad'}.get(k) or f"{c.split(',')[0]} ({y.group(1)})"))
for r in d.REG:
    k,doi=r.split(':',1); c,s=cite(doi); src.append(dict(k=k,type='reg',cit=c,doi=doi,short=s))
glob=[]
for g in d.G:
    c,s=cite(g['doi']); glob.append(dict(g,cit=c,short=s))
    src.append(dict(k=g['k'],type='glob',cit=c,doi=g['doi'],short=s))
keys={r['k'] for r in src}
jur=L('pbdb_jurassic_sites.json'); occ=jur['occurrences']; col={c['oid'][4:]:c for c in jur['collections']}
sites=[dict(s) for s in d.SITES]
for cid,n in d.JUR:
    tx=list(dict.fromkeys(o['tna'] for o in occ if o['cid']=='col:'+cid and o.get('tna'))); c=col[cid]
    tx=[re.sub(r'\(Burmirhynchia\) ','',t) for t in tx]
    sites.append(dict(id='j'+cid,name=n,lat=float(c['lat']),lng=float(c['lng']),prec='approximate',per='Jurassic',age='Bathonian',unit='Namyau Beds',taxa=tx,refs=['buckman1917' if cid in('162337','162338','162339') else 'sahni1940','pbdb'],note='Position from the Paleobiology Database, rounded to about 1 km. Species names are as listed there; many have not been revised since 1940.',url='https://paleobiodb.org/classic/displayCollResults?collection_no='+cid))
PB={'padaukpin':25737,'pyintha':38605,'pwepon':62951,'sinsapya':152592,'mogok':168038,'hirnantian':202727,'kehsi':208999,'namun':209001,'f03':218740,'mpdf1':218741,'lashio':224588,'napeng':44823,'shandol':44822}
poly=L('shan_boundary.json')
def inside(x,y):
    r=False
    for P in poly:
        for R in P:
            for i in range(len(R)):
                (x1,y1),(x2,y2)=R[i-1][:2],R[i][:2]
                if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: r=not r
    return r
def link(n):
    for t in d.TAXA:
        b=t['name'].replace('“','').replace('”','')
        if n.replace('“','').replace('”','')==b: return t['id']
    for t in d.TAXA:
        if t['id'] in('burmirhynchia','holcothyris') and n.startswith(t['name']): return t['id']
    return {'Monograptus sp. (Devonian)':'monograptus-d','Schwagerina yunnanensis':'fusulines','Yangchienia haydeni':'fusulines','Chusenella shanensis':'fusulines'}.get(n)
taxa=[dict(t) for t in d.TAXA]; TI={t['id']:t for t in taxa}
for t in taxa: t['sites']=[]
out=0
for s in sites:
    s['inShan']=inside(s['lng'],s['lat']); s['groups']=d.SITEGROUP.get(s['id'],[]); s['lat']=round(s['lat'],5); s['lng']=round(s['lng'],5)
    if s['id'] in PB: s['url']=f"https://paleobiodb.org/classic/displayCollResults?collection_no={PB[s['id']]}"
    s.pop('src',None); q=[]
    for n in s['taxa']:
        i=link(n); q.append(dict(n=n,**({'id':i} if i else {})))
        if i and s['id'] not in TI[i]['sites']: TI[i]['sites'].append(s['id'])
    s['taxa']=q
    for r in s['refs']: assert r in keys,(s['id'],r)
    if not s['inShan']: out+=1; print('outside:',s['name'],s['lat'],s['lng'])
for t in taxa:
    t['general']=t['id'] in d.GENERAL; t['plain']=t['id'] in d.PLAIN
    for r in t['refs']: assert r in keys,(t['id'],r)
    for r in t['corr']: assert r in {g['k'] for g in glob},(t['id'],r)
    for i in t['imgs']: assert os.path.exists(OUT+'images/'+i['f']+'.jpg'),i
    t['why']=t['why'].replace('@@B',''); 
nb=len({o['tna'] for o in occ if str(o.get('tna')).startswith('Burmirhynchia ') and o['cid'][4:] in {c for c,_ in d.JUR}})
for t in taxa: t['feat']=t['feat'].replace('name dozens of species, @@B.',f'name {nb} species or forms at the mapped sites.')
TI['padaukpin-coral']['sites']=['padaukpin','pwepon']
occG={}
for g,P in L('pbdb_genus_places.json').items():
    if g in {t['genus'] for t in taxa}: occG[g]=P
nout=[s['name'] for s in sites if not s['inShan']]
limits=['<b>Coverage.</b> This is a curated selection, not a complete list. No Carboniferous, Cretaceous or Cenozoic marine fossils are included, and the Permian and Triassic lean on a few well-published localities.',
f'<b>Boundaries.</b> {len(nout)} of {len(sites)} sites fall outside today’s Shan State, mostly around Pyin Oo Lwin and Mandalay. They are kept because the literature treats them as part of the Northern Shan States or the Shan Plateau. The test uses Natural Earth outlines, so sites close to the line may be misplaced.',
'<b>Positions.</b> Map markers move apart when they crowd; a thin line then leads back to the true position. Estimated and area-only positions are drawn with a dashed ring. Two Jurassic localities in the Paleobiology Database, Hpalai and Namhkai, were left out because their positions look wrong for the Namyau Beds.',
'<b>Photos.</b> Cambrian, Ordovician trilobite, Silurian and Jurassic fossils have no photo because no openly licensed image was found. Natural History Museum pictures attached to foraminifer records are register pages, not specimens. Photos keep the published magnification in the caption; their size on screen is not to scale.',
'<b>Global studies.</b> These papers were not downloaded. The evidence given comes from their abstracts, from the Shan State papers that cite them, or from Paleobiology Database entries. “Comparable fauna” means similar age and setting, not proven shared species.',
'<b>Worldwide records.</b> Genus dots show places entered in the Paleobiology Database, rounded to 0.1°. Gaps may mean missing data rather than absence.',
'<b>Names.</b> Fossil names follow the source cited and have not been independently revised.']
geo=L('map_outlines.json')
data=dict(sites=sites,taxa=taxa,**{'global':glob},src=src,occ=occG,geo=geo,fus=d.FUS,bra=d.BRA,limits=limits)
js=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
t=open(HERE+'/template.html',encoding='utf-8').read().replace('/*DATA*/',js)
open(OUT+'index.html','w',encoding='utf-8',newline='\n').write(t)
used={i['f'] for t in taxa for i in t['imgs']}; have={f[:-4] for f in os.listdir(OUT+'images')}
print(len(sites),'sites',len(taxa),'taxa',len(glob),'global',len(used),'images; outside',out,'; unused images',sorted(have-used),'; html KB',len(t)//1024)
