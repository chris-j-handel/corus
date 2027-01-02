/* Her ditty, by itself. No page, no library. From v460 spider, for music, for the animator, and for anyone.
   HerDitty.score()            each note as a plain row
   HerDitty.play(ac, options)  sounds it in a Web Audio context; options: {out, hands:{tune,low}, at}
                               gives back {start, end, notes, stop()}
   The sounding is the same as on the page Her ditty. */
const HerDitty=(()=>{
const primes=n=>{const o=[];for(let p=2,m=n;p<=m;p++)if(m%p===0){o.push(p);while(m%p===0)m/=p}return o};
const lift=n=>{let f=n;while(f<110)f*=2;return f};            // a number sounds at that many swings a second, doubled until an ear can take it
const WALK=[];for(let n=1;n<=17;n++)WALK.push(n);for(let n=16;n>=1;n--)WALK.push(n);   // out to 17, and home the same way
const U=.21;                                                   // one short step
const score=()=>{const S=[];let at=0;WALK.forEach((n,i)=>{
  const last=i===32,d=last?2.6:n===17?4*U:n%2?2*U:U,ps=primes(n),prime=ps[0]===n,add=(hand,key,hz,level,late=0)=>S.push({place:i+1,n,hand,key,hz,at:at+late,len:d,level,prime});
  add('tune',n,2*lift(n),.2);if(prime)add('tune',n,4*lift(n),.045,.01);
  (last?[2,3,5]:ps).forEach(p=>add('low',p,lift(p),last?.075:.06));at+=d});return S};
const hall=ac=>{const L=ac.sampleRate*1.6|0,b=ac.createBuffer(2,L,ac.sampleRate);let s=7;const r=()=>(s=s*16807%2147483647)/2147483647*2-1;
  for(let c=0;c<2;c++){const d=b.getChannelData(c);let y=0;for(let i=0;i<L;i++){y+=.35*(r()-y);d[i]=y*Math.pow(1-i/L,3)}}const v=ac.createConvolver();v.buffer=b;return v};
const room=ac=>{const g=ac.createGain(),wet=ac.createGain(),h=hall(ac),c=ac.createDynamicsCompressor();wet.gain.value=.5;c.threshold.value=-14;c.ratio.value=4;g.connect(c);g.connect(h);h.connect(wet);wet.connect(c);c.connect(ac.destination);return g};
const tone=(ac,to,f,t,d,g,bowed)=>[1,2,3,4,5].forEach(k=>{const o=ac.createOscillator(),a=ac.createGain(),v=g/Math.pow(k,bowed?1.7:1.35),up=bowed?Math.min(.12,d*.35):.018,end=bowed?t+d+.35:t+Math.max(d,.5)*1.9/Math.sqrt(k);
  o.frequency.value=f*k;a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(v,t+up);
  if(bowed){a.gain.setValueAtTime(v,t+Math.max(up,d-.05));a.gain.linearRampToValueAtTime(0,end)}else a.gain.exponentialRampToValueAtTime(.0004,end);
  o.connect(a);a.connect(to);o.start(t);o.stop(end+.03)});
let hallOf=new WeakMap();
const play=(ac,o={})=>{const notes=score(),start=o.at??ac.currentTime+.12,hand={};let out=o.out;if(!out){out=hallOf.get(ac)||room(ac);hallOf.set(ac,out)}
  const master=ac.createGain();master.connect(out);for(const h of['tune','low']){hand[h]=ac.createGain();hand[h].gain.value=o.hands&&o.hands[h]===false?0:1;hand[h].connect(master)}
  notes.forEach(x=>tone(ac,hand[x.hand],x.hz,start+x.at,x.len,x.level,x.hand==='low'));
  const z=notes[notes.length-1];return{start,end:start+z.at+z.len+.6,notes,hand:(h,on)=>hand[h].gain.setTargetAtTime(on?1:0,ac.currentTime,.03),stop(){master.gain.setTargetAtTime(0,ac.currentTime,.05);setTimeout(()=>master.disconnect(),500)}}};
return{score,play,room,tone,primes,lift,WALK,U}})();
if(typeof module!=='undefined')module.exports=HerDitty;
