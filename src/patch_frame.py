# v143: real proportions. Shoulders come in to where a real man's joints are, waists stay a real size on every build
P="/home/claude/fo/index_fo.html";s=open(P).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r('s.src="players3.js"','s.src="players4.js"')
r("sw=clamp(pw(.7),.92,1.09)*(.25+.75*B.sh)*(1-(ht-78)*.003)*(1+V[1]*.04),","sw=clamp(pw(.6),.94,1.06)*(.45+.55*B.sh)*.905*(1-(ht-78)*.003)*(1+V[1]*.035),")
# skinny builds lose a little at the waist, not all of it
r("ww=pw(1.6)*B.be*(1+V[2]*.06),wd=pw(1.8)*B.be*(1+V[2]*.08)","be9=B.be<1?1-(1-B.be)*.55:B.be,ww=pw(1.25)*be9*(1+V[2]*.05),wd=pw(1.4)*be9*(1+V[2]*.06)")
r("cw*.65+sw*.35","cw*.65+sw/.905*.35")
r(")*.935,lL=",")*.945,lL=")
# his hands still hang outside his hips
r("sx:(sw+ww)/2,V}","sx:(sw/.905+ww)/2+Math.max(0,ht-76)*.006+.035,V}")
r(".20,[x+.72,1.33+yb,z],.20,lt,30)",".20,[x+.72,1.33+yb,z],.20,lt,120)");r(".18,[x+.70,y+yb,-8.02-(y-2.3)*.12],.18,lt,30)",".18,[x+.70,y+yb,-8.02-(y-2.3)*.12],.18,lt,120)")
# coaches: the jacket was cut to hide the old wasp waist. It doesn't need to any more
r("belly:B[3],bod:","belly:B[3]*.45,bod:");r("B:{sh:.97,be:B[2],lg:0,th:.97,ar:.84}","B:{sh:1.02,be:B[2]*.93,lg:0,th:.97,ar:.84}")
r("p+=n*(ot<1.5?.10:.085);p.x*=1.+(ot<1.5?.085:.06)*","p+=n*(ot<1.5?.075:.085);p.x*=1.+(ot<1.5?.025:.03)*")
r("p+=n*(ot<1.5?.05:.12)*smoothstep(12.6,11.6,y)","p+=n*(ot<1.5?.05:.09)*smoothstep(12.6,11.6,y)")
# long pants are one piece: the upper part tucks into the leg instead of ending in a step, and both parts take the light the same way
r("(k2.w>3.5?mix(.92,1.12,smoothstep(2.,8.5,p0.y))*.84+.10+.09*smoothstep(8.8,10.6,p0.y)","(k2.w>3.5?mix(.92,1.12,smoothstep(2.,8.5,p0.y))*.84+.04+.16*smoothstep(7.0,7.9,p0.y)+.03*smoothstep(8.8,10.6,p0.y)")
r("cth=pt==2||pt==3?1.:0.;\nfloat SH=","cth=pt==2||pt==3||pt==0&&fl>2.5&&sk<.5?1.:0.;\nfloat SH=")
r("p.xz+=ld/ll*max(0.,wr-ll)*ub*","p.xz+=ld/ll*(k2.w>2.5?clamp(ll,wr,wr+.05)-ll:max(0.,wr-ll))*ub*")
r("*smoothstep(.95,1.25,p0.y);p+=n*.10*ub;}","*smoothstep(.95,1.25,p0.y);p+=n*.10*ub;if(k2.w>2.5&&pt==0)n=normalize(mix(n,vec3(ld.x/ll,0.,ld.y/ll),.8*ub));}")
r("+.12+.25*smoothstep(8.8,10.6,p0.y)),ub);}","+.12+.25*smoothstep(8.8,10.6,p0.y)),ub);if(k2.w>2.5)n=normalize(mix(n,vec3(ld.x/ll,0.,ld.y/ll),.8*ub));}")
open(P,"w").write(s);print("frame ok")
