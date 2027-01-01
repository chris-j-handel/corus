/* her eight legs as eight selves, shown: the small picture in the now box, and the figure of the eighteenth lesson. In the figure the same three functions execute
   with the viewer's own openings and touches; it is apart from the film's own executing. */
const E8SAY=['','Two sets, one then the other. No leg rests.','All eight together: a turn, then a rest.','One leg has parted. The parting goes across and along.'];
{const g=$('e8l'),NS='http://www.w3.org/2000/svg',at=i=>[(i&1)?12:84,[10,28,48,66][i>>1],(i&1)?41:55,[24,30,42,50][i>>1]];
 for(let i=0;i<8;i++){const[x,y,hx,hy]=at(i),l=document.createElementNS(NS,'line');l.setAttribute('x1',hx);l.setAttribute('y1',hy);l.setAttribute('x2',x);l.setAttribute('y2',y);g.appendChild(l)}
 for(let i=0;i<8;i++){const[x,y]=at(i),c=document.createElementNS(NS,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',6);g.appendChild(c);e8El.push(c)}}
function e8Update(t){const m=E8.at(t);if(m===e8Key)return;e8Key=m;
  for(let i=0;i<8;i++){const v=E8.SH[m*8+i],c=e8El[i];c.setAttribute('class',v>0?'p':v<0?'m':'z');c.setAttribute('r',v?6:3)}
  $('e8s').textContent=E8SAY[E8.ST[m]]}
{const F={S:null,q:new Set(),log:[],hold:false,sh:null,said:''},NM=['Right first','Left first','Right second','Left second','Right third','Left third','Right hind','Left hind'],G=$('e8g'),B=[];
 const gl=v=>v>0?'+':v<0?'\u2212':'0',priors=()=>{const pr=[];for(let i=0;i<8;i++)pr.push(E8.prior(F.S,i));return pr};
 for(let i=0;i<8;i++){const b=document.createElement('button');b.type='button';b.style.gridColumn=(i&1)?'1':'3';b.style.gridRow=String((i>>1)+1);
   b.onclick=()=>{F.q.add(i);paint()};G.appendChild(b);B.push(b)}
 const paint=()=>{const pr=priors();
   B.forEach((b,i)=>{const v=F.sh?F.sh[i]:pr[i];b.className=(v>0?'p':v<0?'m':'z')+(F.q.has(i)?' q':'');b.textContent=gl(v);
     b.setAttribute('aria-label',NM[i]+' leg, '+(F.sh?'sharing ':'holding ')+(v>0?'plus':v<0?'minus':'nought')+(F.q.has(i)?'. One parity is on its way to it.':'. Press to give it one parity.'))});
   $('e8fs').textContent=(F.sh?E8SAY[E8.state(pr,F.sh)]:pr.every(v=>v===pr[0])?'Opened alike.':'Opened as two sets.')+(F.said?' '+F.said:'')
     +(F.q.size?' One parity reaches the '+[...F.q].map(i=>NM[i].toLowerCase()).join(' and the ')+' leg with the next moment.':'');
   $('e8fl').textContent=F.log.slice(-6).join('\n')};
 const openF=f=>{F.S=E8.open(f);F.q.clear();F.log=[];F.sh=null;F.said='';paint()};
 const step=()=>{const was=priors(),to=[...F.q];for(const i of to)F.S.get(i)[1].push([1,1]);F.q.clear();
   const sh=[];for(const[i,[p,r]]of F.S)sh[i]=new Map(_1_now_existing(p,r)[0]).get(1)||0;
   F.S=_17_next_existing(F.S,E8.C);F.sh=sh;
   F.said=to.length?to.map(i=>'With that parity the '+NM[i].toLowerCase()+' leg '+(sh[i]===0?'rests: what it received agrees with what it held.':'inverts.')).join(' '):'';
   F.log.push('left '+[1,3,5,7].map(i=>gl(sh[i])).join(' ')+'    right '+[0,2,4,6].map(i=>gl(sh[i])).join(' '));if(F.log.length>40)F.log.shift();paint()};
 $('e8fa').onclick=()=>openF(()=>1);$('e8fb').onclick=()=>openF(i=>((i>>1)+(i&1))%2?1:-1);$('e8fn').onclick=()=>step();
 $('e8fh').onclick=()=>{F.hold=!F.hold;$('e8fh').textContent=F.hold?'Go on':'Hold';$('e8fh').setAttribute('aria-pressed',String(F.hold))};
 openF(()=>1);
 setInterval(()=>{if(st.view!=='lessons'||F.hold||document.visibilityState!=='visible')return;const r=G.getBoundingClientRect();if(r.bottom>0&&r.top<innerHeight)step()},900);
 E8.fig={F,step,open:openF,priors}}
