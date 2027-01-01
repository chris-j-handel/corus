/* Her voice, off until asked for. She tells her story in passages, and the journey goes on between them. A passage opens behind the journey. It says
   what she did since then: her prior ending (the last thing her passage before named) as done, and the things the journey has passed since, at the
   most VOX.CAP sentences, the earliest let go. Then what she does now, or does again. Then her two next thens: the next two things not yet told.
   Each sentence is made as she comes to it, from the journey as it stands then: the prior is read and the next is said. So the journey passes what
   she aimed at, and her next passage passes the journey. A thing is told once in a telling, and a jump in the film opens the telling anew.
   The film does not wait for her and her words are not set to its pace. A passage opens with the journey past her prior ending and a new thing to
   tell, after an empty between (VOX.GAP) and a beat of watching (VOX.BEAT); a breath stands between her sentences (VOX.BR). With the film held she
   ends her passage and holds; with the film at its end she tells what is left, with no nexts. The voice is the device's own (the Web Speech API):
   the one chosen in the seventeenth lesson, else British English and a woman's where the device has one.
   TELL: the first line of a thing she tells -> [as done, as now, as aimed at, the other lines of that one act]; 0 stands for the line as her story has it. */
const TELL=new Map(__TELL__);
// each caption's row as a thing she tells. A line that tells no move of hers follows the move before it, where that move is told as done
const VU=[],VUat=[];{let ab=[];sim.caps.forEach((c,i)=>{const h=VOICE.get(c.s)||c.s,f=TELL.get(h);
  if(f){VU.push({i,t:c.t,k:h,w:f[0],n:f[1]||h,a:f[2]||f[1]||h,tail:''});ab=f[3]}else if(VU.length&&ab.indexOf(h)<0)VU[VU.length-1].tail+=' '+h;
  VUat[i]=Math.max(0,VU.length-1)})}
var VOX={can:'speechSynthesis'in window&&typeof SpeechSynthesisUtterance==='function',on:false,v:null,key:new Set(),tl:new Set(),ptr:-1,n:0,P:null,pend:null,u:null,busy:false,
  q:[],t0:0,until:0,free:0,nx:0,row:-1,rowAt:0,log:[],GAP:__GAP__,BEAT:600,BR:400,CAP:__CAP__};
function voxRank(v){const n=v.name+' '+(v.voiceURI||''),gb=/^en[-_]GB/i.test(v.lang);      // British English first, then a woman's name, then a voice of better make; a voice made as a novelty last
  return(gb?100:/^en[-_](IE|AU|NZ|ZA|IN)/i.test(v.lang)?30:0)+(/female|woman|sonia|libby|maisie|hazel|susan|kate\b|serena|martha|stephanie|emma|amy\b|alice|lily|isabella|bella|olivia|abbi|hollie|\bmia\b|samantha|karen|moira|tessa|fiona|zira|aria\b|jenny|\bava\b|allison|victoria|joanna|salli|kendra|kimberly|\bivy\b|nicole|\bzoe\b|catherine|\bnicky\b|joelle|noelle/i.test(n)?50
    :/\bmale\b|\bman\b|daniel|george|ryan|thomas|oliver|arthur|alfie|elliot|ethan|noah|malcolm|gordon|rishi|bruce|aaron|david|\bmark\b|james|\bguy\b|christopher|\beric\b|roger|steffan|brian|andrew|\balex\b|\btom\b|\blee\b|matthew|joey|justin|russell|\bevan\b|nathan|\bjamie\b/i.test(n)?-60:10)+(/natural|neural|premium|enhanced|online|\bsiri\b/i.test(n)?45:0)
    -(/eddy|\bflo\b|grandma|grandpa|\breed\b|rocko|sandy|shelley|albert|bad news|bahh|\bbells\b|boing|bubbles|cellos|good news|jester|\borgan\b|superstar|trinoids|whisper|wobble|zarvox|\bfred\b|junior|kathy|ralph|princess|compact|espeak/i.test(n)?240:0)}
function voxVoices(){return VOX.can?[...speechSynthesis.getVoices()].filter(v=>/^en([-_]|$)/i.test(v.lang)).sort((a,b)=>voxRank(b)-voxRank(a)):[]}
function voxPick(){const L=voxVoices();let w=null;try{w=localStorage.getItem('aiming-voice')}catch(_){}return L.find(v=>v.name===w)||L[0]||null}      // the voice chosen on this device, else the first by rank
function voxChoose(name){const v=voxVoices().find(x=>x.name===name);if(!v)return;VOX.v=v;try{localStorage.setItem('aiming-voice',name)}catch(_){}voxLab()}
function voxFill(){const e=$('voxsel'),L=voxVoices();$('voxrow').hidden=!L.length;e.textContent='';
  for(const v of L){const o=document.createElement('option');o.value=v.name;o.textContent=v.name+' · '+v.lang;e.appendChild(o)}if(VOX.v)e.value=VOX.v.name}
function voxLab(){const b=$('vox');b.setAttribute('aria-pressed',VOX.on);b.title='Her story, told aloud in passages'+(VOX.v?'. Voice: '+VOX.v.name:'')}
const voxLow=s=>/^I\b/.test(s)?s:s[0].toLowerCase()+s.slice(1),voxOne=s=>(s.match(/^[^.]+\./)||[s])[0];
// a long sentence is said in parts of one or two short sentences, with a short breath between: some devices stop a long saying part-way
const voxCut=txt=>{const out=[];let cur='';for(const p of txt.match(/[^.]+\.+|[^.]+$/g)||[txt]){const t=p.trim();if(!t)continue;
  if(cur&&(cur+' '+t).split(/\s+/).length>18){out.push(cur);cur=t}else cur=cur?cur+' '+t:t}if(cur)out.push(cur);return out};
// one sentence of a passage. s0: her prior ending, or the first thing since; s: a thing since; n0, n, n2: what she does now, the first of a telling, or again; a1, a2: her two next thens
function voxLine(kind,k){const u=VU[k],tail=kind[0]==='s'&&u.tail&&!VOX.tl.has(k)?u.tail:'';if(tail)VOX.tl.add(k);
  return(kind==='s0'?'Since then, '+voxLow(u.w):kind==='s'?u.w:kind==='n0'?u.n:kind==='n'?'And now, '+voxLow(u.n):kind==='n2'?'And now, again, '+voxLow(voxOne(u.n)):kind==='a1'?'Next, '+voxLow(u.a):'And then, '+voxLow(u.a))+tail}
function voxSay(txt,atOnce){if(!VOX.on||!VOX.v)return;const S=speechSynthesis,u=new SpeechSynthesisUtterance(txt);u.voice=VOX.v;u.lang=VOX.v.lang;u.rate=.92;u.pitch=1;
  VOX.busy=true;VOX.u=u;VOX.t0=performance.now();VOX.until=VOX.t0+(txt.split(/\s+/).length*.9+5)*1000;u.onend=u.onerror=()=>{if(VOX.u===u)voxEnd()};
  if(S.speaking||S.pending){S.cancel();if(atOnce)S.speak(u);else setTimeout(()=>{if(VOX.u===u)S.speak(u)},60)}else S.speak(u)}
function voxEnd(){const n=performance.now();VOX.busy=false;VOX.u=null;if(VOX.q.length)VOX.pend={txt:VOX.q.shift(),at:n+260};else VOX.nx=n+VOX.BR}
// is there a new thing to tell: a thing the journey has passed since her prior ending, or a now not yet told
function voxNew(j,end){for(let x=VOX.ptr+1;x<(end?j+1:j);x++)if(!VOX.key.has(VU[x].k))return true;return!end&&!VOX.key.has(VU[j].k)}
// her next sentence, made from the journey as it stands: j is the thing the journey is at
function voxNext(j,end){const P=VOX.P;let k=-1,kind='';
  if(P.ph===0){                                                                              // what she did since then
    if(!P.ns){k=VOX.ptr;kind='s0'}
    else{const C=[];for(let x=VOX.ptr+1;x<j;x++)if(!VOX.key.has(VU[x].k)&&!C.some(y=>VU[y].k===VU[x].k))C.push(x);
      if(C.length&&P.ns<VOX.CAP){k=C[Math.max(0,C.length-(VOX.CAP-P.ns))];kind='s'}else P.ph=1}
    if(k>=0)P.ns++}
  if(k<0&&P.ph===1){P.ph=2;if(j>VOX.ptr){k=j;kind=VOX.key.has(VU[j].k)?'n2':P.ns?'n':'n0'}}      // what she does now
  if(k<0&&P.ph===2&&P.na<2&&!end){                                                           // her two next thens: the thing the journey is at, if not yet told, or one ahead of it
    for(let x=Math.max(VOX.ptr+1,j);x<VU.length;x++)if(!VOX.key.has(VU[x].k)){k=x;kind=P.na?'a2':'a1';break}
    if(k>=0)P.na++}
  if(k<0){VOX.P=null;VOX.free=performance.now()+VOX.GAP;return}
  const txt=voxLine(kind,k);VOX.key.add(VU[k].k);if(k>VOX.ptr)VOX.ptr=k;
  VOX.q=voxCut(txt);VOX.log.push([kind,k,txt,VOX.q.length,j,performance.now()]);if(VOX.log.length>300)VOX.log.shift();
  VOX.pend={txt:VOX.q.shift(),at:performance.now()+(kind==='n'||kind==='n2'?180:kind==='a1'?140:0)}}      // a longer breath before the now, and before her aiming
function voxTick(){if(!VOX.on)return;const n=performance.now(),S=speechSynthesis;
  if(VOX.busy&&(n>VOX.until||(n>VOX.t0+700&&!S.speaking&&!S.pending)))voxEnd();      // a device that does not say when a sentence has ended
  const j=VUat[sim.capIx(st.t)],end=st.t>=sim.T-1e-6;if(j!==VOX.row){VOX.row=j;VOX.rowAt=n}
  if(VOX.busy)return;
  if(VOX.pend){if(n>=VOX.pend.at){const p=VOX.pend;VOX.pend=null;voxSay(p.txt)}return}
  if(VOX.P){if(n>=VOX.nx)voxNext(j,end);return}
  if(n<VOX.free||n<VOX.rowAt+VOX.BEAT||!(st.playing||end))return;      // the between is kept; with the film held she holds too
  if(VOX.n&&!(j>VOX.ptr&&voxNew(j,end)))return;      // some journey between her passages: it has passed her prior ending, and brings a new thing
  VOX.P={ph:VOX.n?0:1,ns:0,na:0};VOX.n++;voxNext(j,end)}
function voxReset(){VOX.key.clear();VOX.tl.clear();VOX.q.length=0;VOX.ptr=-1;VOX.n=0;VOX.P=null;VOX.pend=null;VOX.free=0;VOX.nx=0;VOX.row=-1}
function voxSeek(){if(!VOX||!VOX.on)return;voxReset();if(VOX.busy){speechSynthesis.cancel();VOX.busy=false;VOX.u=null}}
function voxOn(v,quiet){if(!VOX.can)return;if(v&&!VOX.v)VOX.v=voxPick();
  if(v&&!VOX.v){const b=$('vox');b.textContent='Voice: none here';setTimeout(()=>{b.textContent='Voice'},2600);return}
  VOX.on=!!v;voxLab();voxReset();if(VOX.busy||!VOX.on){speechSynthesis.cancel();VOX.busy=false;VOX.u=null}
  if(!VOX.on)return;
  if(quiet){const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}      // from a lesson's button: her first passage opens a beat after the film opens there
  else{VOX.P={ph:1,ns:0,na:0};VOX.n=1;voxNext(VUat[sim.capIx(st.t)],st.t>=sim.T-1e-6);if(VOX.pend){const p=VOX.pend;VOX.pend=null;voxSay(p.txt,1)}}}      // from the chip: what she does now, at once, then her two next thens
$('vox').onclick=()=>voxOn(!VOX.on);$('voxsel').onchange=()=>voxChoose($('voxsel').value);$('voxtry').onclick=()=>{voxChoose($('voxsel').value);voxOn(true)};
if(VOX.can){VOX.v=voxPick();speechSynthesis.onvoiceschanged=()=>{if(!VOX.on||!VOX.v)VOX.v=voxPick();voxLab();voxFill()}}else $('vox').hidden=true;voxLab();voxFill();
