/* ---- feet on the floor: a soft dark patch where each shoe meets the wood, and a wider, lighter one under the body */
function ctShade(g){const gl=g.gl,h=g.hp;if(!h||!h.bone||!g.eye)return;if(!g.bq9){const D=new Float32Array(9*6*72);g.bq9={D,q:g.mkq9(D,true)};}
 const D=g.bq9.D;let n=0;const put=(x,z,r,rz,y,a)=>{if(n>=72||a<.02)return;const P=[[x-r,z-rz,0,0],[x+r,z-rz,1,0],[x+r,z+rz,1,1],[x-r,z+rz,0,1]];let o=n*54;for(const i of[0,1,2,0,2,3]){const p=P[i];D[o]=p[0];D[o+1]=y;D[o+2]=p[1];D[o+3]=p[2];D[o+4]=p[3];D[o+5]=0;D[o+6]=0;D[o+7]=0;D[o+8]=a;o+=9;}n++;};
 const B=HP.BI,F=[B.LeftFoot,B.RightFoot],b=h.bone,R=Math.min(h.n,40),X=(i,p,k)=>b[i+k*4]*p[0]+b[i+k*4+1]*p[1]+b[i+k*4+2]*p[2]+b[i+k*4+3];
 for(let r=0;r<R;r++){const o=r*372,E=r>=10?h.ex&&h.ex[r]:null;if(r>=10&&(!E||E.x9===-1))continue;const hx=X(o,[0,11,0],0),hz=X(o,[0,11,0],2);if(!(Math.abs(hx-47)<75&&Math.abs(hz-25)<48)||hz<-5.5)continue;let lo=9;for(let s=0;s<2;s++){const p=[s?-2.31:2.31,.1,.42],i=o+F[s]*12,x=X(i,p,0),y=X(i,p,1),z=X(i,p,2),u=Math.max(0,1-Math.max(0,y-.06)/1.0);lo=Math.min(lo,y);put(x,z,.86,.86,.055,.62*u*u);}
  put(hx,hz,2.5,2.5,.052,.27*Math.max(0,1-Math.max(0,lo)/3.2));}
 if(!n)return;gl.bindBuffer(gl.ARRAY_BUFFER,g.bq9.q.b);gl.bufferSubData(gl.ARRAY_BUFFER,0,D.subarray(0,n*54));gl.bindVertexArray(g.bq9.q.vao);gl.uniform1i(g.qp.u.uK,7);gl.drawArrays(gl.TRIANGLES,0,n*6);}
/* ---- how close the camera sits. The bigger the players, the more of the work on them you see */
const ZMK={n:["Normal",1],c:["Close",.84],x:["Closer",.72]};
function zmGet(){if(!ZMK[UI.zm9])UI.zm9=ZMK[lsGet("hdZm")]?lsGet("hdZm"):"n";return UI.zm9;}
/* a tighter shot has to follow the ball more */
function zmCam(g,e,c,fv,as,dt){const A=ARC,k=ZMK[zmGet()][1];if(k>=1||g.rp||A.show||A.cu||A.cc||A.eh||A.intro>0||g.as<1&&0){g.zmx=undefined;return fv;}const b=g.bp||[47,5,25],me=A.P[A.ctrl],bx=b[0]*.7+(me&&me.rx!==undefined?me.rx:b[0])*.3,bz=b[2]*.7+(me&&me.ry!==undefined?me.ry:b[2])*.3,w=(1-k)*1.55,tx=(bx-c[0])*w,tz=(bz-c[2])*w*(g3Follow()?0:.75);if(g.zmx===undefined||g.fade>.95){g.zmx=g3Follow()?0:tx;g.zmz=tz;g.zmx_v=g.zmz_v=0;}else{flS(g,"zmx",g3Follow()?0:tx,3,dt);flS(g,"zmz",tz,3,dt);}c[0]+=g.zmx;c[2]+=g.zmz;if(g3Follow())c[1]-=(1-k)*6;return fv*(A.ft?1-(1-k)*.4:k);}
/* the men on the bench don't all sit the same way */
function bnSit(s,i){const k=(i*5+s*3+(ARC.per||1))%7;return k===1||k===5?{ovk:"cross_arms"}:k===0||k===3?{x9:{look:[ARC.ball.x,ARC.ball.y],ik:{L:[-.16,2.70,1.85],R:[.16,2.62,1.80],eL:[-.9,-.4,.1],eR:[.9,-.4,.1],w:.95}}}:k===6?{x9:{look:[ARC.ball.x,ARC.ball.y],ik:{L:[-.80,2.50,1.45],R:[-.10,2.72,1.70],eR:[.9,-.4,.1],w:.95}}}:{};}
