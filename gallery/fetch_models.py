import csv,urllib.request,re,os,sys,concurrent.futures as cf
B="/Users/liucong/.orca/bots/bot-5/调研/P&G结构设计/"
S="/private/var/folders/q_/hcllx13937n6dpby8fp6st740000gn/T/opencode/gal/"
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131'}
sk=list(csv.DictReader(open(B+'架构调研/sku_matrix.csv',encoding='utf-8-sig')))
models={}
for x in sk:
    m=x['model_code']
    if m in models: continue
    models[m]={'family':x['family'],'series':x['series'],'name':x['model_name']}
BASE='https://www.braun.de/de-de/male-grooming/stylers-and-trimmers/'
def url_of(m,d):
    f=d['family']; s=d['series']; low=m.lower()
    if f=='BT': return BASE+f'beard-trimmer/beard-trimmer-{low}'
    if f=='AIO': return BASE+f'all-in-one-trimmers/all-in-one-series-{s}-{low}'
    if f=='BG': return BASE+f'body-groomer/body-groomer-{low}'
    return None
def work(item):
    m,d=item; u=url_of(m,d)
    if not u: return (m,d['family'],d['series'],'','','无可用 URL 规则')
    try:
        raw=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20).read().decode('utf-8','ignore')
    except Exception as e:
        return (m,d['family'],d['series'],u,'',f'页面 {getattr(e,"code","ERR")}')
    imgs=re.findall(r'(https://images\.ctfassets\.net/[^"\\ ]+?pdp-[^"\\ ]+?\.(?:jpg|png|webp))',raw)
    if not imgs:
        imgs=re.findall(r'(https://images\.ctfassets\.net/[^"\\ ]+?\.(?:jpg|png|webp))',raw)
    imgs=[i for i in imgs if m.lower() in i.lower()] or imgs
    if not imgs: return (m,d['family'],d['series'],u,'','页面无产品图')
    for cand in imgs[:3]:
        try:
            data=urllib.request.urlopen(urllib.request.Request(cand,headers=UA),timeout=20).read()
            if len(data)>2000:
                fn=f'产品图/{m}.jpg'; open(S+fn,'wb').write(data)
                return (m,d['family'],d['series'],u,fn,f'{len(data)}')
        except Exception: continue
    return (m,d['family'],d['series'],u,'','图下载失败')
rows=[]
with cf.ThreadPoolExecutor(max_workers=5) as ex:
    for r in ex.map(work, list(models.items())):
        rows.append(r); print(r[0],r[5],flush=True)
ok=[r for r in rows if r[4]]
print(f"DONE {len(ok)}/{len(rows)}")
w=csv.writer(open(S+'产品索引.csv','w',newline='',encoding='utf-8-sig'))
w.writerow(['型号','族','档','文件','页面URL','结果'])
for r in sorted(rows):
    w.writerow([r[0],r[1],f"S{r[2]}",r[4],r[3],r[5]])
