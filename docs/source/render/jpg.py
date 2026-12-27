# final renders -> web images: stills (jpg), walk (webp), thumbnails, mini-map.  args: hi dir, walk dir
from PIL import Image
import os,sys
R=os.path.dirname(os.path.abspath(__file__))+'/';hi,wk,nt=sys.argv[1:4];os.makedirs(R+'web',exist_ok=True);os.makedirs(R+'wweb',exist_ok=True)
for f in sorted(os.listdir(hi)):
    n=f[:-4];i=Image.open(f'{hi}/{f}').convert('RGB')
    if n=='pano':continue
    i.save(R+f'web/{n}.jpg',quality=86,optimize=True,progressive=True);i.resize((320,180),3).save(R+f'web/t_{n}.jpg',quality=80)
    if n=='top':
        k=i.width/130;c=lambda s,d:((s+25)*k,i.height/2-(d-6)*k)  # ortho camera over (40,6), 130 m wide
        a,b=c(-25,25),c(103,-21);m=i.crop((round(a[0]),round(a[1]),round(b[0]),round(b[1])));M=Image.new('RGB',(round(131*k),m.height),m.getpixel((0,m.height//2)));M.paste(m,(round(3*k),0));M.resize((1310,460),3).save(R+'web/map.jpg',quality=82)
os.makedirs(R+'nweb',exist_ok=True)
def one(q):
    d,o,f=q;i=Image.open(f'{d}/{f}').convert('RGB');i.save(R+f'{o}/{f[:-4]}.webp',quality=84,method=5);w,h=i.size
    if o=='wweb' and f[:3]=='r06':i.crop((int(w*.20),int(h*.29),int(w*.52),int(h*.65))).resize((320,180),3).save(R+'web/t_pano.jpg',quality=80)
from concurrent.futures import ThreadPoolExecutor as T
with T(4) as e:list(e.map(one,[(wk,'wweb',f) for f in sorted(os.listdir(wk))]+[(nt,'nweb',f) for f in sorted(os.listdir(nt))]))
S=lambda d:sum(os.path.getsize(R+d+'/'+f) for f in os.listdir(R+d))//10**6;print('stills MB',S('web'),'walk MB',S('wweb'),'evening MB',S('nweb'),len(os.listdir(R+'wweb')))
