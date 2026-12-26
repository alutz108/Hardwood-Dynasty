# Clean look: every network has its own small score box
import re
s=open("index_fo.html").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the network is the network again; the clean look only changes the shape of the box
r('const TVN={cl:{n:"",s:"",f:"Clean box",ac:"#ffffff",ink:"#10141c",d:"A small score box in the corner and nothing else."},hw:','const TVN={hw:')
r('if(!A)return "hw";if(lkC())return "cl";if(!A.tv9)','if(!A)return "hw";if(!A.tv9)')
r('return k==="cs"||k==="rw"||k==="cl"?56:','return lkC()||k==="cs"||k==="rw"?56:')
r('function tvUpL(d){const k=tvKey(),e=tvEm();return ','function tvUpL(d){const k=tvKey(),e=tvEm();return lkC()?d:')
r('el.className="tvb tv-"+k;lkCls();','el.className=lkC()?"tvb tv-cl cb-"+k:"tvb tv-"+k;lkCls();')
r('if(!el.classList.contains("tv-"+C.k))','if(!el.classList.contains((lkC()?"cb-":"tv-")+C.k))')
css='''.tv-cl .v-net{gap:.35em;font-size:.8em;letter-spacing:.07em}
.tv .cb-hw,.tv .cb-bl,.tv .cb-cs,.tv .cb-hm,.tv .cb-rw{width:14em}
/* Hardwood Sports: black and gold, cut corners */
.cb-hw .v-net{display:flex!important;align-self:flex-start;background:var(--ac);color:var(--ink);padding:.3em 1.3em .3em .7em;font-style:italic;font-weight:800;clip-path:polygon(0 0,100% 0,calc(100% - .9em) 100%,0 100%)}
.cb-hw .v-row{border-radius:0;clip-path:polygon(0 0,100% 0,100% calc(100% - .8em),calc(100% - .8em) 100%,0 100%);border-left:.3em solid var(--ac)}
.cb-hw .v-lg{display:flex!important;margin-right:.45em}.cb-hw .v-lg svg,.cb-hw .v-lg img{width:1.7em;height:1.7em}
.cb-hw .v-t{padding-left:.45em;border-bottom-color:#0a0d14}
.cb-hw .v-ab{font-style:italic}
.cb-hw .v-sc{background:#0a0d14;color:var(--ac)}
.cb-hw .v-m{background:#0a0d14;border-top:2px solid var(--ac);padding-right:1.1em}
/* Baseline Network: dark glass, rounded, a stripe of color */
.cb-bl .v-row{border-radius:.9em;background:rgba(9,17,29,.90);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}
.cb-bl .v-t{background:none;color:#fff;border-bottom:1px solid rgba(255,255,255,.12);padding-left:1.25em}
.cb-bl .v-t::before{content:"";position:absolute;left:.6em;top:.45em;bottom:.45em;width:.32em;border-radius:.2em;background:var(--ln);box-shadow:0 0 0 1px rgba(255,255,255,.35)}
.cb-bl .v-sc{background:none;color:#fff}
.cb-bl .v-ps{border-left-color:var(--ac)}
.cb-bl .v-m{background:var(--ac);color:var(--ink);justify-content:space-between;padding:0 1em}
.cb-bl .v-sh{color:var(--ink)}.cb-bl .v-sh.low,.cb-bl .v-ck.low{color:#a3081c}
/* Coast TV: white card, coral foot */
.cb-cs .v-row{border-radius:0;background:#fbfaf6}
.cb-cs .v-t{background:#fbfaf6;color:#141b28;border-left:.5em solid var(--c);border-bottom:1px solid #dcd9d0;padding-left:.55em}
.cb-cs .v-sc{background:#141b28;color:#fff}
.cb-cs .v-ps{border-left-color:var(--ac)}
.cb-cs .v-m{background:var(--ac);color:#1b0a03}
.cb-cs .v-sh{color:#1b0a03}.cb-cs .v-sh.low,.cb-cs .v-ck.low{color:#8d0008}
.cb-cs .v-net{display:flex!important;background:#141b28;color:#fff;padding:.3em .7em}.cb-cs .v-net b{color:var(--ac)}
/* The Bracket: one low strip */
.tv .cb-br{width:auto}
.cb-br .v-net{display:flex!important;align-self:flex-end;color:var(--ac);padding:0 .1em .35em;font-weight:800;text-shadow:0 1px 3px rgba(0,0,0,.9)}
.cb-br .v-row{flex-direction:row;border-radius:0;border-bottom:.22em solid var(--ac)}
.cb-br .v-t{order:0;border-bottom:0;padding-left:.6em;background:var(--c)}.cb-br .v-t:last-child{order:3}
.cb-br .v-w{min-width:3.9em;flex:none}.cb-br .v-rk{font-size:.75em}
.cb-br .v-sc{min-width:1.75em;background:#10141c;color:#fff}
.cb-br .v-ps{margin-right:.35em}
.cb-br .v-bn{font-size:.52em;margin-right:.5em}
.cb-br .v-m{order:4;height:auto;gap:.55em;padding:0 .7em}
.cb-br .v-sh{color:var(--ac)}
/* Hometown TV: painted in the home colors */
.cb-hm .v-net{display:flex!important;justify-content:center;background:var(--hc);color:var(--hk);padding:.34em .7em;border-radius:.45em .45em 0 0}
.cb-hm .v-row{border-radius:0 0 .45em .45em;box-shadow:0 0 0 .18em var(--hc)}
.cb-hm .v-lg{display:flex!important;margin-right:.45em}.cb-hm .v-lg svg,.cb-hm .v-lg img{width:1.7em;height:1.7em}
.cb-hm .v-t{padding-left:.4em}
.cb-hm .v-m{background:var(--hc);color:var(--hk)}
.cb-hm .v-sh{color:var(--hk)}.cb-hm .v-sh.low,.cb-hm .v-ck.low{color:#ffdf3d}
/* Rewind: a chunky box in the upper corner */
.tv .cb-rw{right:auto;left:max(22px,2.4vw);bottom:auto;top:max(20px,3.6vh);font-family:"Arial Black",Impact,Arial,sans-serif;width:12.5em;filter:none}
.cb-rw .v-row{border-radius:0;border:.22em solid;border-color:#8fa0ff #0a1040 #0a1040 #8fa0ff;background:#1a2a8c}
.cb-rw .v-t{background:none;color:#fff;border-bottom:0;height:1.8em;padding-left:.55em}
.cb-rw .v-ab{font-size:1.3em;text-shadow:.09em .09em 0 #000}
.cb-rw .v-sc{background:none;color:var(--ac);font-size:1.45em;text-shadow:.09em .09em 0 #000}
.cb-rw .v-ps{border-left-color:var(--ac)}
.cb-rw .v-m{background:#0a1040;color:#fff;height:1.75em;padding:0 .55em}
.cb-rw .v-ck{font-size:1.15em}.cb-rw .v-sh{font-size:1.05em;color:var(--ac)}.cb-rw .v-pe{font-size:.85em}
'''
css+='''.tv .tv-cl .v-t .v-bn{position:static;transform:none;order:1;margin:0 .6em 0 0;padding:0;background:none;color:inherit}.tv-cl .v-ps{order:2}.tv-cl .v-sc{order:3}\n'''
i=s.index('.tv.lkc .arc-call{');s=s[:i]+css+s[i:].replace('.tv.lkc .arc-call{','.tv.tv.tv.lkc .arc-call{',1)
open("index_fo.html","w").write(s);open("game.js","w").write("\n".join(re.findall(r"<script>([\s\S]*?)</script>",s)));print("ok nets")
