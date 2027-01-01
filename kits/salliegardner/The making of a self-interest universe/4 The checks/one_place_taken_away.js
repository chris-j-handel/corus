
const fs=require('fs');const B=JSON.parse(fs.readFileSync('/tmp/hole/base.json'));const N=B.N,dF=-1,kk=i=>(((i*dF)%N)+N)%N;
const nextFrom=(T,room,first,kk)=>{
    const here=T[T.length-1],one=T[T.length-2],two=T[T.length-3],way=(a,b)=>(((b.i-a.i)%N+N)%N===1?1:-1);
    const folded=!!one&&one.i===here.i;                                              // is or is not, the first
    const d=!one?first:folded?(two?-way(two,one):-first):way(one,here);
    const nx=(here.i+d+N)%N;let Ln=here.L;
    if(d===first&&kk(nx)===0)Ln--;else if(d!==first&&kk(here.i)===0)Ln++;
    if(Ln<0)return null;
    let mine=null;for(let k=T.length-1;k>=0;k--)if(T[k].i===nx){mine=T[k];break}
    const is=mine?Ln<mine.L:Ln<=room[nx];                                            // is or is not, the second
    if(is)return{i:nx,L:Ln,d,folded,is:1,ask:{i:nx,L:Ln}};
    if(here.L<1)return null;
    return{i:here.i,L:here.L-1,d:-d,hp:1,folded,is:0,ask:{i:nx,L:Ln}}};
  
const go=(room,hole)=>{const s=[{i:B.pri[0].i,L:B.pri[0].L,hp:0}];let why='';
 for(let g=0;g<6000;g++){let e=nextFrom(s,room,dF,kk);if(!e){why='no lap further in';break}
  if(hole&&e.is&&e.i===hole[0]&&e.L===hole[1]){const h=s[s.length-1];if(h.L<1){why='stopped at the missing place';break}e={i:h.i,L:h.L-1,d:-e.d,hp:1,is:0,byhole:1}}
  s.push(e)} return{s,why}};
const key=e=>e.i+'|'+e.L,base=go(B.lev0),same=base.s.length===B.pri.length&&base.s.every((e,k)=>e.i===B.pri[k].i&&e.L===B.pri[k].L&&!!e.hp===!!B.pri[k].hp);
const S0=new Set(base.s.map(key));const out={same,n:base.s.length,uniq:S0.size,folds:base.s.filter(e=>e.hp).length,errors:B.errors,A:[],Brun:[]};
let lastFold=0;base.s.forEach((e,k)=>{if(e.hp)lastFold=k});out.lastFold=lastFold;
const sum=(r,k)=>{const S=new Set(r.s.map(key));let first=0;while(first<Math.min(r.s.length,base.s.length)&&key(r.s[first])===key(base.s[first])&&!!r.s[first].hp===!!base.s[first].hp)first++;
 const miss=[...S0].filter(x=>!S.has(x)).length,extra=[...S].filter(x=>!S0.has(x)).length;
 const inner=new Set(r.s.filter(e=>e.L===0).map(e=>e.i)).size, radii=new Set(r.s.map(e=>e.i)).size;
 return{k,i:base.s[k].i,L:base.s[k].L,n:r.s.length,folds:r.s.filter(e=>e.hp).length,first:first===base.s.length&&r.s.length===base.s.length?null:first,miss,extra,inner,radii,twice:r.s.length-S.size,why:r.why}};
// A: her rule as written; one radius's room is one lap less, each radius in turn, and nothing set again
for(let j=0;j<N;j++){const room=B.lev0.slice();room[j]--;const r=go(room);const x=sum(r,base.s.findIndex(e=>e.i===j));x.j=j;out.A.push(x)}
// B: one place of the finished web is not there, and her second question can meet it; each place after her last fold, in turn
for(let k=lastFold+1;k<base.s.length;k++)out.Brun.push(sum(go(B.lev0,[base.s[k].i,base.s[k].L]),k));
out.baseInner=new Set(base.s.filter(e=>e.L===0).map(e=>e.i)).size;out.baseWhy=base.why;
fs.writeFileSync('/tmp/hole/out.json',JSON.stringify(out));
