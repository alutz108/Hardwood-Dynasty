/* ============ the people in the stands: real clothes, all kinds of builds ============ */
/* what each one has on: a tee, a hoodie, a quarter-zip, a polo, or a team jersey over a plain tee */
function pwFan(o9,i,r,CO){const u=o9.u,k=o9.k,H=n=>{const v=Math.sin(i*12.9898+n*78.233)*43758.5453;return v-Math.floor(v);},w=k<3||k===6?H(1)<.44:false,g=H(2),lm=c=>c[0]*.3+c[1]*.6+c[2]*.1,
  ot=k===3?3:k===1?(g<.52?4:g<.74?5:g<.90?2.25:4):k===2?(g<.45?4:g<.70?2.25:g<.86?2:5):(g<.40?4:g<.64?2.25:g<.80?2:g<.92?3:5),
  sh=[1,.80,.90,.70,1,.86,.76][Math.floor(H(3)*7)],gy=[0,0,.10,.22,0,.14][Math.floor(H(4)*6)],L0=lm(o9.col),dk=L0>.75?[1,.93,.97,.88][i%4]:sh,col=o9.col.map(c=>clamp((c+(L0-c)*gy)*dk+.012,0,1)),
  lt=lm(col)>.5,pr=lt?(CO&&lm(CO[0])<.5?CO[0]:[.10,.12,.18]):CO&&lm(CO[1])>.55?CO[1]:[.90,.90,.88],un=lt?[.16,.17,.20]:[[.86,.86,.86],[.48,.49,.52],[.10,.11,.13]][Math.floor(H(5)*3)],
  jeans=[[.115,.150,.235],[.075,.095,.150],[.215,.285,.400],[.050,.052,.060],[.300,.255,.185],[.150,.155,.170]],pt=k===3?o9.pants:jeans[Math.floor(H(6)*6)],ht=(w?63:67)+Math.floor(H(7)*8),bm=w?20.5+H(8)*7:22+H(8)*9,
  hs=w?[13,15,13,15,14][Math.floor(H(9)*5)]:[11,3,1,12,11,2,0,10,13,1,9,4][Math.floor(H(9)*12)],x=new Array(48).fill(0);
 x[0]=o9.hs===4?6:hs;x[1]=w||o9.k===1?0:[0,1,0,3,0,0,2,0,6][Math.floor(H(10)*9)];x[2]=.8;x[4]=.16;x[5]=.09;x[6]=.05;x[45]=ot;x[47]=1;x[46]=w?H(8)*.12:Math.max(0,(bm-26)*.055);
 return {ot,w,bod:{wt:Math.round(bm*ht*ht/703),ht,ws:ht+(w?0:1),bmi:bm,B:{sh:w?.74:.90+H(11)*.06,be:(w?.90:.98)+(bm-24)*.018,lg:0,th:w?1.0:.95,ar:(w?.60:.74)+(bm-24)*.010},v:[H(12)-.5,(H(13)-.5)*.6,0,0,0]},
  par:{skin:o9.skin,cell:-1,base:col,hs:x[0]===0?-1:.05,trim:pt,flag:4,hair:o9.hair,fat:0,shoe:[[.88,.88,.88],[.10,.10,.11],[.55,.56,.58],[.80,.78,.72]][i%4],m1:u*1.4-.5,m2:((i*37)%10)/8-.5,lh:1,x,kx:[...un,0,...pr,0,0,0,0,0,0,0,0,0]}};}
