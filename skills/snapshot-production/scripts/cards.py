from PIL import Image, ImageDraw, ImageFont
import textwrap,sys,json
F='/Users/neiltayloradmin/Library/Fonts/MMOM/'
CREAM=(246,239,225); CHAR=(45,41,38); RUST=(191,87,0)
W,H=1080,1920
def font(n,s): return ImageFont.truetype(F+n,s)
def tracked(d,y,text,f,fill,track=8):
    w=sum(d.textlength(c,font=f) for c in text)+track*(len(text)-1); x=(W-w)/2
    for c in text: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+track
def card(path,head,sub,meta,head_italic=False):
    im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
    hf=font('Lora-Italic.ttf' if head_italic else 'Lora-Regular.ttf',76)
    lines=textwrap.wrap(head,20); lh=100
    block=len(lines)*lh; y0=(H-block)/2-40
    tracked(d,y0-150,'SNAPSHOT',font('DMSans-SemiBold.ttf',34),RUST,10)
    d.line([(W/2-60,y0-80),(W/2+60,y0-80)],fill=RUST,width=4)
    for i,l in enumerate(lines):
        d.text((W/2,y0+i*lh),l,font=hf,fill=CHAR,anchor='ma')
    y=y0+block+50
    if sub: d.text((W/2,y),sub,font=font('Lora-Italic.ttf',48),fill=CHAR,anchor='ma'); y+=90
    tracked(d,y+20,meta.upper(),font('DMSans-Medium.ttf',28),(110,100,92),6)
    im.save(path)
spec=json.loads(sys.argv[1])
for p,h,s,m in spec: card(p,h,s,m)
