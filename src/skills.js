/* ============ skill symbols: read straight from a player's ratings ============ */
const SKB={thr:["Sharpshooter","Three-point shooting",{s:"M7.6 6.2H16L11.6 11C15 10.8 17.2 12.7 17.2 15.2C17.2 17.9 15 19.6 12.1 19.6C9.8 19.6 7.9 18.6 6.9 16.7",w:2.9}],
 dnk:["High flyer","Dunking",{f:"M11.3 18.5C5.6 17.8 1.8 13.2 1.6 5.2C3.6 7.2 5.6 8 7.6 8.3C6.4 7.2 5.8 5.9 5.7 4.4C9.2 6.4 11.3 9.4 11.3 13.4ZM12.7 18.5C18.4 17.8 22.2 13.2 22.4 5.2C20.4 7.2 18.4 8 16.4 8.3C17.6 7.2 18.2 5.9 18.3 4.4C14.8 6.4 12.7 9.4 12.7 13.4Z"}],
 blk:["Shot blocker","Shot blocking",{s:"M8.3 12V5.6M11.5 11V3.9M14.7 11V4.6M17.8 12.5V7.2",w:2.5,f:"M7 11H19V15.6C19 19 16.6 21 13.2 21C10.6 21 9.2 20 7.9 18L4.2 13.6C3.2 12.2 4.9 10.7 6.2 11.8L7 12.6Z"}],
 drb:["Ankle breaker","Ball handling",{s:"M4 3.6L9.6 7.2L6 11L12.4 14.2",w:2.4,f:"M16.3 12.2A4.6 4.6 0 1 1 16.29 12.2Z"}],
 pas:["Floor general","Passing",{s:"M3.4 16.5C6 9.5 11 7.2 18.4 7.6M14 3.2L19.4 7.7L14.6 12.6",w:2.7,f:"M4.4 15.2A2.6 2.6 0 1 1 4.39 15.2Z"}],
 reb:["Glass cleaner","Rebounding",{s:"M4.4 3.8H19.6M12 21V9M6.4 14L12 8.2L17.6 14",w:2.7}],
 pdf:["Lockdown defender","Perimeter defense",{s:"M8.2 11V8A3.8 3.8 0 0 1 15.8 8V11",w:2.6,f:"M5.4 10.8H18.6V20.6H5.4Z"}],
 stl:["Pickpocket","Steals",{s:"M5.6 4.4C7.6 9.6 7.8 14.4 6 19.8M11.6 3.4C13.6 9.4 13.8 14.8 12 20.8M17.6 4.4C19.6 9.6 19.8 14.4 18 19.8",w:2.5}],
 fin:["Finisher","Scoring at the rim",{s:"M4.6 11.6H19.4M6.6 12L9.4 20.6H14.6L17.4 12M12 12V20.4",w:2.1,f:"M12 2.4A3.5 3.5 0 1 1 11.99 2.4Z"}],
 mid:["Mid-range scorer","Mid-range shooting",{s:"M12 3.6A8.4 8.4 0 1 1 11.99 3.6Z",w:2.4,f:"M12 8.4A3.6 3.6 0 1 1 11.99 8.4Z"}],
 idf:["Paint protector","Interior defense",{f:"M12 2.6L20 5.6V11.6C20 16.4 16.8 19.8 12 21.6C7.2 19.8 4 16.4 4 11.6V5.6Z"}],
 spd:["Speedster","Speed",{f:"M13.8 2.2L4.8 13.6H10.8L9 21.8L19.2 9.6H12.8Z"}]};
const SKT=[["Gold","#ffc83a",88],["Silver","#d3dae3",79],["Bronze","#d9935c",70]];
/* a symbol means a skill that stands out: high for the country, and high for him. Five at most. */
function skillsOf(p){if(!p)return [];let x;try{x=X(p);}catch(e){return [];}const K=Object.keys(SKB),m=K.reduce((a,k)=>a+x[k],0)/K.length,o=[];K.forEach(k=>{const v=x[k];let t=SKT.findIndex(z=>v>=z[2]);if(t<0&&v>=62&&v>=m+11)t=2;if(t<0||v<m-1)return;o.push({k,t,v,w:v+(v-m)*.9});});return o.sort((a,b)=>b.w-a.w).slice(0,5);}
function skSvg(k,t,z){const g=SKB[k][2],c="#14181f";return `<svg class="skb" width="${z}" height="${z}" viewBox="-2 -2 28 28" role="img" aria-label="${SKT[t][0]} ${SKB[k][0]}"><title>${SKT[t][0]} ${SKB[k][0]}: ${SKB[k][1]}</title><circle cx="12" cy="12" r="14" fill="${SKT[t][1]}"/>${g.f?`<path d="${g.f}" fill="${c}"/>`:""}${g.s?`<path d="${g.s}" fill="none" stroke="${c}" stroke-width="${g.w}" stroke-linecap="round" stroke-linejoin="round"/>`:""}</svg>`;}
/* small row beside a name */
function skRow(p,n,z){if(UI.noSk)return "";const L=skillsOf(p).slice(0,n||3);return L.length?` <span class="skr">${L.map(b=>skSvg(b.k,b.t,z||16)).join("")}</span>`:"";}
/* full list on a player's card */
function skCard(p){const L=skillsOf(p);return L.length?`<div class="skc">${L.map(b=>`<span class="sm">${skSvg(b.k,b.t,20)} ${SKT[b.t][0]} ${SKB[b.k][0].toLowerCase()}</span>`).join("")}</div>`:"";}
function skGuide(){UI.modal=`<h3>Skill symbols</h3><p class="sm muted">Symbols show the skills that make a player stand out. They come from his ratings, so they change as he develops. A name shows his best three; his card shows up to five.</p><div class="row sm" style="gap:14px;margin:8px 0">${SKT.map(([n,c,v],i)=>`<span class="row" style="gap:5px"><i style="width:14px;height:14px;border-radius:50%;background:${c}"></i>${n}: ${v}+</span>`).join("")}</div><div class="list">${Object.keys(SKB).map(k=>`<div class="li sm">${skSvg(k,0,26)}<div class="grow"><b>${SKB[k][0]}</b><div class="muted">${SKB[k][1]}</div></div></div>`).join("")}</div><div class="btns"><button class="btn pri" data-act="close">Done</button><button class="btn" data-act="sktog">Symbols by names: ${UI.noSk?"Off":"On"}</button></div>`;render();}
try{UI.noSk=localStorage.getItem("hdNoSk")==="1";}catch(e){}
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest('[data-act="skguide"],[data-act="sktog"]');if(!b)return;if(b.dataset.act==="sktog"){UI.noSk=!UI.noSk;try{localStorage.setItem("hdNoSk",UI.noSk?"1":"0");}catch(x){}}skGuide();});
/* in-game: drawn once per size, then stamped */
const SKC={};function skImg(k,t){const id=k+t;if(SKC[id])return SKC[id];const c=document.createElement("canvas");c.width=c.height=56;const x=c.getContext("2d"),g=SKB[k][2];x.scale(2,2);x.translate(2,2);x.fillStyle=SKT[t][1];x.beginPath();x.arc(12,12,14,0,7);x.fill();x.fillStyle=x.strokeStyle="#14181f";if(g.f)x.fill(new Path2D(g.f));if(g.s){x.lineWidth=g.w;x.lineCap=x.lineJoin="round";x.stroke(new Path2D(g.s));}return SKC[id]=c;}
function skPlay(q){return UI.noSk?[]:(q.skb||(q.skb=skillsOf(q.p).slice(0,3)));}
function skDraw(c,x,y,L,z){L.forEach((b,i)=>c.drawImage(skImg(b.k,b.t),x+i*(z+2),y,z,z));}
