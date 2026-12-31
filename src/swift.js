/* ============ a substitution repaints only the men who changed ============
   It used to paint all ten jerseys and shoes again and hand the chip 9 million dots in one go: a freeze at every sub.
   Now each new man is one small picture, one a frame, behind the wipe. */
const jcSig=q=>q.team+"|"+q.p.id+"|"+jnum(q.p)+"|"+q.p.ln;
/* what is painted on the sheets right now */
function jcMark(A,h){h.jcG=A.gk.slice();h.jcP=A.P.slice(0,10).map(jcSig);}
function kcMark(A,h){h.kcP=ksList(A).map(o=>o.m+JSON.stringify(o.c));}
/* one man's front and back */
function jcMan(c,A,q,wc){const K=A.gk[q.team],n=String(jnum(q.p));kBody(c,2048,1024,K,K.base);kFront(c,K,wc,n);c.save();c.translate(1024,0);kShoulder(c,K);c.restore();if(!K.nb)kText(c,q.p.ln.toUpperCase(),1536,250,372,84,K.f==="b"||K.f==="s"||K.f==="w"?"b":"o",K.num,null,0);kText(c,n,1536,K.nb?430:480,400,330,K.n,K.num,K.ol,0);}
/* false: the uniforms themselves changed, so everything has to be done again */
function jcQueue(g,A){const h=g.hp;if(!h||!h.jcP||!h.kcP||!h.sho||!h.jer||h.jcG.some((K,i)=>K!==A.gk[i]))return false;const Q=h.jcQ=[];A.P.slice(0,10).forEach((q,i)=>{if(jcSig(q)!==h.jcP[i])Q.push(["j",i]);});ksList(A).forEach((o,i)=>{if(o.m+JSON.stringify(o.c)!==h.kcP[i])Q.push(["k",i]);});/* the ones you're looking at first */const me=A.P.indexOf(A.ball&&A.ball.h);Q.sort((a,b)=>(a[1]===me?0:1)-(b[1]===me?0:1)||(a[0]==="k")-(b[0]==="k"));g.jerD=1;return true;}
const jcCv=(h,k,w,H)=>{const Z=h[k]||(h[k]=document.createElement("canvas"));if(Z.width!==w)Z.width=w;if(Z.height!==H)Z.height=H;return Z;};
function jcTick(g){const h=g.hp,A=ARC;if(!h||!h.jcQ||!h.jcQ.length)return;const gl=g.gl,[k,i]=h.jcQ.shift();try{gl.activeTexture(gl.TEXTURE0);if(k==="j"){const q=A.P[i],W=h.jw,cw=W/2,ch=W/5,cy=i>>1,y0=Math.ceil(cy*ch-.001),y1=Math.floor((cy+1)*ch+.001),Z=jcCv(h,"jcZ",cw,y1-y0),c=Z.getContext("2d",{willReadFrequently:true}),t=q.team;if(!h.jcW||h.jcWK!==h.jcG){h.jcW=h.jcG.map(kWord);h.jcWK=h.jcG;}c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cw,y1-y0);c.save();c.translate(0,cy*ch-y0);c.scale(cw/2048,ch/1024);jcMan(c,A,q,h.jcW[t]);c.restore();gl.bindTexture(gl.TEXTURE_2D,h.jer);gl.texSubImage2D(gl.TEXTURE_2D,0,(i%2)*cw,y0,gl.RGBA,gl.UNSIGNED_BYTE,Z);h.jcP[i]=jcSig(q);h.jcM=1;}
  else{const o=ksList(A)[i],W=h.jw>=2048?512:256,H=W/2,Z=jcCv(h,"kcZ",W,H),c=Z.getContext("2d",{willReadFrequently:true});c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,H);ksPaint(c,W,H,o.m,o.c);gl.bindTexture(gl.TEXTURE_2D,h.sho);gl.texSubImage2D(gl.TEXTURE_2D,0,(i%2)*W,(i>>1)*H,gl.RGBA,gl.UNSIGNED_BYTE,Z);h.kcP[i]=o.m+JSON.stringify(o.c);h.kcM=1;}
  if(!h.jcQ.length){if(h.jcM){gl.bindTexture(gl.TEXTURE_2D,h.jer);gl.generateMipmap(gl.TEXTURE_2D);}if(h.kcM){gl.bindTexture(gl.TEXTURE_2D,h.sho);gl.generateMipmap(gl.TEXTURE_2D);}h.jcM=h.kcM=0;}}catch(e){console.warn("sub",e);h.jcQ=null;h.jcP=null;A.kitD=1;arcRedress();}}
/* players' triangles in two groups: skin, hair and shoes first, cloth last. The far side of an arm never shows, so it isn't painted.
   Cloth keeps both sides up close, where you can see into a jersey */
function hpSplit(D,M,ix){const st=M.st,part=i=>i<M.nv?D.mesh[i*st+6]:0,cut=[],o2=M.i0+M.i1+FCD.ti.length;[[0,M.i0],[M.i0,M.i1],[o2,HPL.a.length],[o2+HPL.a.length,HPL.b.length]].forEach(([o,n])=>{const a=[],b=[];for(let i=o;i<o+n;i+=3){const p=part(ix[i]);(p===2||p===3?b:a).push(ix[i],ix[i+1],ix[i+2]);}ix.set(a,o);ix.set(b,o+a.length);cut.push(a.length);});return cut;}
