import json,glob,os,re
w=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for f in glob.glob(I+'/*.in'):
 d=json.load(open(f,encoding='utf-8'))
 s={x.lower()for x in w(d['message'])if len(x)>2}
 u=[h[6:]for h in d['history']if h[:6]=='user: ']
 c=[h[11:]for h in d['history']if h[:11]=='companion: ']
 n=lambda t:[x for x in w(t)if x!='I'and x[0].isupper()]
 r=[]
 for t in u:
  if any(len(x)>2 and x.lower()in s for x in w(t)):r+=[x for x in n(t)if x not in r]
 p=' '.join([d['name']+',',M[d['mood']]]+r+['today'])
 if c and[x.lower()for x in w(p)]==[x.lower()for x in w(c[-1])]:p+=' again'
 os.makedirs(O,exist_ok=True)
 json.dump({'reply':p,'remember':['met '+x for x in dict.fromkeys(n(d['message']))]},open(O+'/'+f[len(I)+1:-3]+'.out','w',encoding='utf-8'))
