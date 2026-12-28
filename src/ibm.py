# python3 ibm.py FILE OUTDIR TEAM SCEN SECS FPS OFFTEAM PRE : clean frames of an inbound for a video
import re
v=open('/home/claude/fo/ibv.py').read()
v=v.replace("'560','456'","'960','540'").replace("ibv_'+SCEN","ibm_'+SCEN")
v=v.replace("im=Image.open(OUT+\"/f.png\").convert(\"RGB\").resize((380,310));ImageDraw.Draw(im).text((5,4),str(n)+\" \"+tg,fill=\"yellow\");I.append(im)","Image.open(OUT+\"/f.png\").convert(\"RGB\").save(\"%s/%04d.jpg\"%(OUTP,n),quality=93)")
i=v.index("            cols=6;");j=v.index("'''+src[j:]");v=v[:i]+v[j:]
v=v.replace("let e;if(SC==='make'||SC==='press'||SC==='base')e=[CP[0]+d*(SC==='base'?-11:12),5.6,CP[1]+(CP[1]>25?-7.5:7.5)];","let e;if(SC!=='side')return [[mir(OT,SC==='base'?83:10),6.6,46.5],[CP[0]*.8+mir(OT,SC==='base'?86:5)*.2,4.1,CP[1]*.85+25*.15],.62];")
v=v.replace(".arc-bar,#tvb,#arcCv2",".arc-bar,#tvb,.tvs,#arcSub,.arc-top")
exec(compile(v,'ibm','exec'))
