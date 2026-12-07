from PIL import Image, ImageDraw, ImageFont
import glob, math
_F=glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0]
def _font(sz): return ImageFont.truetype(_F,sz)
def _text(t,w,h,color,ss):
    f=_font(200); tmp=Image.new('L',(2000,400),0); d=ImageDraw.Draw(tmp); d.text((50,50),t,font=f,fill=255)
    tmp=tmp.crop(tmp.getbbox()).resize((int(w),int(h)),Image.LANCZOS)
    out=Image.new('RGBA',tmp.size,color); out.putalpha(tmp); return out
def make_badge(n,W=215,H=295,ss=4):
    w,h=W*ss,H*ss
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    org=(255,122,1,255); ring=(226,70,15,255)
    r=w/2; sy=h-r
    d.rectangle([0,0,w,sy],fill=org); d.pieslice([0,sy-r,w,sy+r],0,180,fill=org)
    cx,cy=w/2,sy-0.03*w
    R=0.335*w; d.ellipse([cx-R,cy-R,cx+R,cy+R],fill='white')
    rr=0.42*w; lw=max(2,int(0.016*w)); box=[cx-rr,cy-rr,cx+rr,cy+rr]
    a=12
    d.arc(box,a,180-a,fill=ring,width=lw); d.arc(box,180+a,360-a,fill=ring,width=lw)
    dr=0.03*w
    for ang in (a,180-a,180+a,360-a):
        x=cx+rr*math.cos(math.radians(ang)); y=cy+rr*math.sin(math.radians(ang))
        d.ellipse([x-dr,y-dr,x+dr,y+dr],fill=ring)
    t=_text('ADET',0.80*w,0.145*h,'white',ss); im.alpha_composite(t,(int((w-t.width)/2),int(0.065*h)))
    s='x%d'%n
    tmp=Image.new('L',(2000,400),0); ImageDraw.Draw(tmp).text((50,50),s,font=_font(200),fill=255); bb=tmp.getbbox()
    asp=(bb[2]-bb[0])/(bb[3]-bb[1]); th=0.225*w; tw=asp*th
    if tw>0.50*w: tw=0.50*w; th=tw/asp
    t=_text(s,tw,th,org,ss); im.alpha_composite(t,(int(cx-t.width/2),int(cy-t.height/2)))
    return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    c=Image.new('RGB',(480,330),'white')
    for i,n in enumerate((6,24)):
        b=make_badge(n);c.paste(b,(10+i*240,10),b)
    c.resize((960,660)).save('bcmp.png')
