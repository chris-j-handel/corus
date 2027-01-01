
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

const R=[];for(let k=60;k<base.s.length;k++){const r=go(B.lev0,[base.s[k].i,base.s[k].L]);if(r.why!=='no lap further in')continue;
 const f=r.s.map((e,q)=>e.hp?q:-1).filter(q=>q>=60);const S=new Set(r.s.map(key));
 const way=q=>(((r.s[q].i-r.s[q-1].i)%N+N)%N===1?1:-1);
 // is each tie after the second fold the film's own next, in the film's order?
 const tail=r.s.slice(f[1]).map(key),pos=tail.map(x=>base.s.findIndex(e=>key(e)===x));let inOrder=true;for(let q=1;q<pos.length;q++)if(pos[q]!==pos[q-1]+1)inOrder=false;
 R.push({k,f,gap:f[1]-f[0],before:way(f[0]-1),mid:way(f[0]+1),after:way(f[1]+1>=r.s.length?f[1]-1:f[1]+1),miss:[...S0].filter(x=>!S.has(x)),hole:key(base.s[k]),here:key(r.s[f[0]-1]),f2:key(r.s[f[1]]),left:r.s.length-f[1],inOrder,offs:pos.slice(0,40)})}
fs.writeFileSync('/tmp/hole/seq.json',JSON.stringify(R));