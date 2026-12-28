import os,subprocess
from PIL import Image,ImageDraw,ImageFont
S="/tmp/claude-0/s/262365429612/scratchpad";F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",24);G=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",16)
L=[("mot","Motion","pass, cut, screen away"),("spc","Pace and space","five out, hunting threes"),("run","Run and gun","corners full, at a sprint"),("post","Post-centric","get the big man deep"),("slow","Grind it out","hard screens, one good shot")]
os.makedirs(S+"/mj3",exist_ok=True);n=0
for k,t,s in L:
    for i in range(140):
        im=Image.open(f"{S}/mv_{k}/{i:04d}.jpg").convert("RGB");d=ImageDraw.Draw(im,"RGBA");w=max(d.textlength(t,font=F),d.textlength(s,font=G))+34
        d.rectangle([18,452,18+w,520],fill=(9,13,22,215));d.rectangle([18,452,22,520],fill=(255,189,26,255));d.text((34,460),t,font=F,fill=(255,255,255));d.text((34,492),s,font=G,fill=(190,202,222));im.save(f"{S}/mj3/{n:05d}.jpg",quality=92);n+=1
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","20","-i",S+"/mj3/%05d.jpg","-c:v","libx264","-pix_fmt","yuv420p","-crf","21","-movflags","+faststart",S+"/Five motions.mp4"],check=True);print(n)
