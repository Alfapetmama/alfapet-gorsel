import sys,io
from PIL import Image, ImageChops
from badge import make_badge
def load_white(path):
    im=Image.open(path); im=im.convert('RGBA'); bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im); return bg.convert('RGB')
def crop_content(im,thr=18):
    diff=ImageChops.difference(im,Image.new('RGB',im.size,(255,255,255))).convert('L').point(lambda v:255 if v>thr else 0)
    bb=diff.getbbox(); return (im.crop(bb) if bb else im)
def process(src,out,n=None):
    im=crop_content(load_white(src))
    canvas=Image.new('RGB',(1080,1080),'white')
    if n:
        sc=min(720/im.width,860/im.height)
        nw,nh=max(1,round(im.width*sc)),max(1,round(im.height*sc))
        res=im.resize((nw,nh),Image.LANCZOS)
        px=(1080-nw)//2; py=1014-nh
        canvas.paste(res,(px,py))
        b=make_badge(n); bw,bh=b.size
        bx=min(px+nw-100 if nw>=bw else px+nw-30, 1080-bw-24); bx=max(24,bx)
        by=max(40,min(66,py-bh+30)) if False else max(66,py-bh+30)
        canvas.paste(b,(bx,by),b)
    else:
        box=int(1080*0.91)
        sc=min(box/im.width,box/im.height)
        nw,nh=max(1,round(im.width*sc)),max(1,round(im.height*sc))
        res=im.resize((nw,nh),Image.LANCZOS)
        canvas.paste(res,((1080-nw)//2,(1080-nh)//2))
    q=92
    while True:
        buf=io.BytesIO(); canvas.save(buf,'WEBP',quality=q,method=6)
        if buf.tell()<=300*1024 or q<=40: break
        q-=3
    open(out,'wb').write(buf.getvalue())
    return round(1/ (sc*max(1,1)) if False else sc,2), buf.tell()//1024, q, (im.width,im.height)
