set -e
npx esbuild app.js --bundle --minify --format=iife --outfile=app.min.js --log-level=error
python3 - <<'P'
import base64
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
f='node_modules/@fontsource-variable/jost/files/jost-%s-wght-normal.woff2'
t=open('t.html').read()
import json
d=json.load(open('../work/data.json'));e=json.load(open('../work/d90.json'));q=d['L']['2C']['r'];n=e['L']['2C']['r']['cars']-q['cars'];D=d['L']['2D']['r']
E=d['L']['2E']['r']['cars'];H=d['L']['2F']['r']['cars'];t=t.replace('@@H1',str(H)).replace('@@H2',str(H-3));t=t.replace('@@E1',str(E)).replace('@@E2',str(E-3)).replace('@@N2',str(D['cars'])).replace('@@LA',str(round(D['w22a']))).replace('@@LB',str(round(D['w22']))).replace('@@TR','%.1f'%D['tree']).replace('@@N3',str(D['cars']-3)).replace('@@B',str(d['L']['2B']['r']['cars']-D['cars'])).replace('@@V',str(round(D['ivyL']))).replace('@@G',str(round((q['green']/d['today']['green']-1)*20)*5)).replace('@@S',{1:'one',2:'two',3:'three'}[n]).replace('@@M',str(q['groups'][0]))
import os
R='../r/web/';t=t.replace('window.PHOTO','window.SHOT={'+','.join('%s:"data:image/jpeg;base64,%s"'%(f[:-4],b(R+f)) for f in sorted(os.listdir(R)))+'};window.PHOTO',1)
import sys;sys.path.insert(0,'../r')
from pts import P,K,EVE
t=t.replace('@@E;',json.dumps(EVE)+';',1)
F=d['L']['2F'];p=F['r']['plots'];Wd=['no','one','two','three','four'];t=t.replace('@@QL low',str(sum(l[2]!='w' for l in F['lights']))+' low').replace('@@T more',Wd[d['L']['2B']['r']['cars']-H]+' more').replace('@@O<',f"{p['133/1']} permanent spaces stand on plot 133/1, {p['133/3']} on 133/3 (no. 26) with the delivery area, and {p['133/4']} on 133/4. {F['r']['split']} spaces, counting the delivery area, cross a border.<")
Wk={k:[p[0],p[1],p[2],p[3],[b if a==k else a for a,b in K if k in(a,b)]] for k,p in P.items()};t=t.replace('@@W',json.dumps(Wk,ensure_ascii=False,separators=(',',':')),1)
t=t.replace('<script>window.DATA',''.join(f'<script type="text/plain" id="w_{k}">{b("../r/wweb/"+k+".webp")}</script>\n' for k in P)+''.join(f'<script type="text/plain" id="w_n_{k}">{b("../r/nweb/"+k+".webp")}</script>\n' for k in EVE)+'<script>window.DATA',1)
for k,v in {'@@F1':b(f%'latin'),'@@F2':b(f%'latin-ext'),'@@D':open('../work/data.json').read(),'@@P':b('../work/ortho.jpg'),'@@J':open('app.min.js').read().replace('</script','<\\/script')}.items(): t=t.replace(k,v,1)
open(''+__import__('os').environ.get('OUT','/home/lechblaz/src/local/m26-parking/index.html')+'','w').write(t);print(len(t))
P
