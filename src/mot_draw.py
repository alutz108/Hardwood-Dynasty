import json,math,sys
from PIL import Image,ImageDraw,ImageFont
D={};[D.update(json.load(open(f))) for f in sys.argv[2:]]
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf";f1=ImageFont.truetype(F,30);f2=ImageFont.truetype(F,20);f3=ImageFont.truetype(F,15)
ST=[("mot","MOTION","Pass, cut, screen away. Everybody touches it"),("spc","PACE AND SPACE","Five out, empty lane, hunting threes"),("run","RUN AND GUN","Corners full, lane open, at a sprint"),("post","POST-CENTRIC","Get the big man deep, then play off him"),("slow","GRIND IT OUT","Slow feet, hard screens, one good shot")]
S=9;CW=50*S//1;W0=370;H0=300;n=5;im=Image.new("RGB",(40+n*W0,60*0+5*(H0+72)+20),(14,19,30));d=ImageDraw.Draw(im)
k=W0*.92/50;col={"h":(255,255,255),"a":(255,189,26),"c":(90,200,255),"d":(120,230,140),"e":(255,110,90)}
for r,(s,t,sub) in enumerate(ST):
    y0=20+r*(H0+72);d.text((24,y0),t,font=f1,fill=(255,255,255));d.text((24+d.textlength(t,font=f1)+18,y0+10),sub,font=f2,fill=(160,172,194))
    for c,(key,v) in enumerate([(a,b) for a,b in D.items() if a.startswith(s+":")]):
        X=24+c*W0;Y=y0+44;cw=50*k;ch=34*k+18
        d.rectangle([X,Y,X+cw,Y+ch],fill=(27,38,60),outline=(60,78,112))
        pt=lambda p:(X+(25+p[1])*k,Y+(94-p[0])*k)
        d.rectangle([*pt((94,-6)),*pt((75,6))],outline=(74,96,138),width=2)
        arc=[pt((88.75-22.1*math.sin(a),22.1*math.cos(a))) for a in [i*math.pi/40 for i in range(41)] if abs(22.1*math.cos(a))<21.7];d.line([pt((94,21.65))]+arc+[pt((94,-21.65))],fill=(74,96,138),width=2)
        x,y=pt((88.75,0));d.ellipse([x-4,y-4,x+4,y+4],outline=(255,122,58),width=2)
        for q in "hcdea":
            P=v["P"].get(q) or [];
            if not P:continue
            Q=[pt(p) for p in P]
            if q!="h":
                d.line(Q,fill=col[q],width=4,joint="curve");i=len(Q)-1
                while i>0 and math.dist(Q[i],Q[-1])<9:i-=1
                a=math.atan2(Q[-1][1]-Q[i][1],Q[-1][0]-Q[i][0]);e=Q[-1]
                if math.dist(Q[0],e)>12 or len(set(map(tuple,P)))>12:d.polygon([(e[0]+9*math.cos(a),e[1]+9*math.sin(a)),(e[0]+8*math.cos(a+2.4),e[1]+8*math.sin(a+2.4)),(e[0]+8*math.cos(a-2.4),e[1]+8*math.sin(a-2.4))],fill=col[q])
            x,y=Q[0];R=8;d.ellipse([x-R,y-R,x+R,y+R],fill=col[q],outline=(10,14,22),width=2)
        d.text((X+8,Y+ch-22),v["nm"],font=f3,fill=(255,255,255))
im.save(sys.argv[1],quality=92)
