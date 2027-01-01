/* ---- her eight legs as eight selves. The living file Natural Exploring, 6.8: eight legs are two sides across and four legs along each side.
   Exhibit ONE: a torus of selves, each going along with 9 to the next along, the last to the first, and sharing across with 10 to the next across.
   The film takes her eight legs as that torus, four along and two across: that taking is the film's own. LEGS has them front to hind, her right and then her left.
   A moment comes with each half stride of hers. While she waits head down at the hub a moment comes with the film's own beat, and there the film opens the eight
   again, alike, and gives one + with each moment of a drawn blow or struggle to the leg whose foot lies nearest each radius beside the fly. Each of these is the
   film's own and is said under Sources. What her drawn legs take from it: which legs step together, read with each half stride. ---- */
let e8Key=-1;const e8El=[];
const E8=(()=>{
  const HALF=STR/2,BEAT=.15,K=1,C=new Map();
  for(let i=0;i<8;i++){const a=i>>1,c=i&1;C.set(i+'|9',((a+1)%4)*2+c);C.set(i+'|10',a*2+(1-c))}
  const open=f=>{const S=new Map();for(let i=0;i<8;i++)S.set(i,[[[K,f(i)]],[]]);return S};
  const prior=(S,i)=>{const p=S.get(i)[0];return p.length?p[0][1]:0};
  const state=(pr,sh)=>{let two=true,same=true;for(let i=0;i<8;i++){const a=i>>1,c=i&1;
    if(pr[i]===pr[a*2+(1-c)]||pr[i]===pr[((a+1)%4)*2+c]||sh[i]===0)two=false;if(pr[i]!==pr[0]||sh[i]!==sh[0])same=false}return two?1:same?2:3};      // 1 two sets, 2 all together, 3 a parting going on
  // a step moment where her gait distance passes a half stride
  const steps=[];{let j=0;for(let x=0;x<=sim.T;x+=1/60){const g=sim.pose(x).g;while(g>=(j+1)*HALF){j++;steps.push(x)}}}
  // a window from where she settles head down at the hub to her dash or her climb, or to the film's end
  const wins=[];{const sg=sim.segs;for(let k=0;k<sg.length;k++){const s=sg[k];
      if(s.m!=='waiting, head down'||s.a[0]!==s.b[0]||s.a[1]!==s.b[1]||(wins.length&&s.t0<wins[wins.length-1][1]-1e-9))continue;
      let e=sim.T;for(let q=k+1;q<sg.length;q++)if(sg[q].m==='dash along the radius'||sg[q].m==='climb along the radius'){e=sg[q].t0;break}
      wins.push([s.t0,e])}}
  // where a blow or a struggle is drawn reaching the hub, along the two radii beside the fly
  const tremor=[];for(const P of sim.prey){const rr=[sim.R[P.ri],sim.R[(P.ri+1)%sim.R.length]];tremor.push({t0:P.tHit,t1:P.tHit+.55,rr});for(const b of P.bursts)tremor.push({t0:b[0]+.24,t1:b[1]+.24,rr})}
  const legOn=(r,x)=>{const P=sim.pose(x),ar=Math.atan2(r.tip[1]-sim.H[1],r.tip[0]-sim.H[0]);let best=0,bd=9;
    LEGS.forEach((L,i)=>{let d=Math.abs(P.a+Math.atan2(L[3],L[2])-ar)%TAU;if(d>Math.PI)d=TAU-d;if(d<bd){bd=d;best=i}});return best};
  const inWin=x=>wins.some(w=>x>=w[0]-1e-9&&x<w[1]-1e-9),mom=[{t:0,k:'s'}];
  for(const x of steps)if(x>0&&!inWin(x))mom.push({t:x,k:'s'});
  wins.forEach((w,wi)=>{for(let n=0,x=w[0];x<w[1]-1e-9;n++,x=w[0]+n*BEAT)mom.push({t:x,k:'b',open:n===0,w:wi})});
  mom.sort((a,b)=>a.t-b.t);
  const M=mom.length,SH=new Int8Array(M*8),PR=new Int8Array(M*8),ST=new Uint8Array(M),phi=[],got=[];
  let S=open(i=>((i>>1)+(i&1))%2?1:-1),ph=null;      // Exhibit ONE's opening of a torus: one self with prior −, parities inverting one to the next along and across
  mom.forEach((mo,m)=>{
    if(mo.open){const p0=prior(S,0);S=open(()=>p0)}      // at the hub the film opens the eight again, alike
    if(mo.k==='b')for(const q of tremor)if(mo.t>=q.t0-1e-9&&mo.t<=q.t1+1e-9)for(const r of q.rr){const i=legOn(r,mo.t);S.get(i)[1].push([K,1]);got.push({m,i,t:mo.t})}
    const sh=[],pr=[];for(const[i,[p,r]]of S)sh[i]=new Map(_1_now_existing(p,r)[0]).get(K)||0;
    S=_17_next_existing(S,C);
    for(let i=0;i<8;i++){pr[i]=prior(S,i);SH[m*8+i]=sh[i];PR[m*8+i]=pr[i]}
    ST[m]=state(pr,sh);
    if(mo.k==='s'){const p=pr.map(v=>v===pr[0]?0:.5);if(!ph||p.some((v,i)=>v!==ph[i])){phi.push({t:mo.t,p});ph=p}}});
  const at=x=>{let lo=0,hi=M;while(lo<hi){const m=(lo+hi)>>1;if(mom[m].t<=x+1e-9)lo=m+1;else hi=m}return Math.max(0,lo-1)};
  const phiAt=(i,x)=>{let k=phi.length-1;while(k>0&&phi[k].t>x)k--;const v=phi[k].p[i];
    return k>0&&x-phi[k].t<.3&&phi[k-1].p[i]!==v?{v,was:phi[k-1].p[i],u:ease((x-phi[k].t)/.3)}:{v}};
  return{at,phiAt,mom,SH,PR,ST,phi,wins,tremor,got,steps,C,open,prior,state,BEAT,HALF}})();
