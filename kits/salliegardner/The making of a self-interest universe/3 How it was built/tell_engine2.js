/* Her voice, off until asked for. She tells her story in passages, and the journey goes on between them. A passage opens behind the journey. It says
   what she did since then: her prior ending (the last thing her passage before named) as done, and the things the journey has passed since, at the
   most VOX.CAP sentences, the earliest let go. Then what she does now, or does again. Then her two next thens: the next two things not yet told.
   Each sentence is made as she comes to it, from the journey as it stands then: the prior is read and the next is said. So the journey passes what
   she aimed at, and her next passage passes the journey. A thing is told once in a telling, and a jump in the film opens the telling anew.
   The film does not wait for her and her words are not set to its pace. A passage opens with the journey past her prior ending and a new thing to
   tell, after an empty between (VOX.GAP) and a beat of watching (VOX.BEAT); a breath stands between her sentences (VOX.BR). With the film held she
   ends her passage and holds; with the film at its end she tells what is left, with no nexts. Her voice is a recorded one: each sentence she can
   say is a file in voice/, said once by the speech model Kokoro for this film. Where a recording does not come, and where a device's own voice is
   chosen in the seventeenth lesson, the device says the sentence (the Web Speech API).
   TELL: the first line of a thing she tells -> [as done, as now, as aimed at, the other lines of that one act]; 0 stands for the line as her story has it. */
const TELL=new Map(__TELL__);
// each caption's row as a thing she tells. A line that tells no move of hers follows the move before it, where that move is told as done
const VU=[],VUat=[],VK=[...TELL.keys()],VREC='*rec';{let ab=[];sim.caps.forEach((c,i)=>{const h=VOICE.get(c.s)||c.s,f=TELL.get(h);
  if(f){VU.push({i,t:c.t,k:h,q:VK.indexOf(h),w:f[0],n:f[1]||h,a:f[2]||f[1]||h,tail:''});ab=f[3]}else if(VU.length&&ab.indexOf(h)<0)VU[VU.length-1].tail+=' '+h;
  VUat[i]=Math.max(0,VU.length-1)})}
var VOX={can:true,keep:true,told:false,sp:'speechSynthesis'in window&&typeof SpeechSynthesisUtterance==='function',rec:true,au:null,dev:false,blob:new Map(),got:new Set(),DIR:'voice/',on:false,v:null,key:new Set(),tl:new Set(),ptr:-1,n:0,P:null,pend:null,u:null,busy:false,
  q:[],t0:0,until:0,free:0,nx:0,row:-1,rowAt:0,log:[],GAP:7000,BEAT:600,BR:400,CAP:4};
function voxRank(v){const n=v.name+' '+(v.voiceURI||''),gb=/^en[-_]GB/i.test(v.lang);      // British English first, then a woman's name, then a voice of better make; a voice made as a novelty last
  return(gb?100:/^en[-_](IE|AU|NZ|ZA|IN)/i.test(v.lang)?30:0)+(/female|woman|sonia|libby|maisie|hazel|susan|kate\b|serena|martha|stephanie|emma|amy\b|alice|lily|isabella|bella|olivia|abbi|hollie|\bmia\b|samantha|karen|moira|tessa|fiona|zira|aria\b|jenny|\bava\b|allison|victoria|joanna|salli|kendra|kimberly|\bivy\b|nicole|\bzoe\b|catherine|\bnicky\b|joelle|noelle/i.test(n)?50
    :/\bmale\b|\bman\b|daniel|george|ryan|thomas|oliver|arthur|alfie|elliot|ethan|noah|malcolm|gordon|rishi|bruce|aaron|david|\bmark\b|james|\bguy\b|christopher|\beric\b|roger|steffan|brian|andrew|\balex\b|\btom\b|\blee\b|matthew|joey|justin|russell|\bevan\b|nathan|\bjamie\b/i.test(n)?-60:10)+(/natural|neural|premium|enhanced|online|\bsiri\b/i.test(n)?45:0)
    -(/eddy|\bflo\b|grandma|grandpa|\breed\b|rocko|sandy|shelley|albert|bad news|bahh|\bbells\b|boing|bubbles|cellos|good news|jester|\borgan\b|superstar|trinoids|whisper|wobble|zarvox|\bfred\b|junior|kathy|ralph|princess|compact|espeak/i.test(n)?240:0)}
function voxVoices(){return VOX.sp?[...speechSynthesis.getVoices()].filter(v=>/^en([-_]|$)/i.test(v.lang)).sort((a,b)=>voxRank(b)-voxRank(a)):[]}
function voxPick(){const L=voxVoices();let w=null;try{w=localStorage.getItem('aiming-voice')}catch(_){}const v=L.find(x=>x.name===w);VOX.rec=!v;return v||L[0]||null}      // her recorded voice, unless a voice of the device was chosen here; the device's first by rank stands by
function voxChoose(name){if(name!==VREC){const v=voxVoices().find(x=>x.name===name);if(!v)return;VOX.v=v}VOX.rec=name===VREC;try{localStorage.setItem('aiming-voice',name)}catch(_){}voxLab()}
function voxFill(){const e=$('voxsel'),L=voxVoices(),add=(v,t)=>{const o=document.createElement('option');o.value=v;o.textContent=t;e.appendChild(o)};e.textContent='';
  add(VREC,'Her recorded voice');for(const v of L)add(v.name,v.name+' · '+v.lang);e.value=VOX.rec||!VOX.v?VREC:VOX.v.name}
function voxLab(){const b=$('vox');b.setAttribute('aria-pressed',VOX.on);b.title='Her story, told aloud in passages. Voice: '+(VOX.rec||!VOX.v?'recorded':VOX.v.name)}
const voxLow=s=>/^I\b/.test(s)?s:s[0].toLowerCase()+s.slice(1),voxOne=s=>(s.match(/^[^.]+\./)||[s])[0];
// a long sentence is said in parts of one or two short sentences, with a short breath between: some devices stop a long saying part-way
const voxCut=txt=>{const out=[];let cur='';for(const p of txt.match(/[^.]+\.+|[^.]+$/g)||[txt]){const t=p.trim();if(!t)continue;
  if(cur&&(cur+' '+t).split(/\s+/).length>18){out.push(cur);cur=t}else cur=cur?cur+' '+t:t}if(cur)out.push(cur);return out};
// one sentence of a passage. s0: her prior ending, or the first thing since; s: a thing since; n0, n, n2: what she does now, the first of a telling, or again; a1, a2: her two next thens
function voxLine(kind,k){const u=VU[k],tail=kind[0]==='s'&&u.tail&&!VOX.tl.has(k)?u.tail:'';if(tail)VOX.tl.add(k);
  return(kind==='s0'?'Since then, '+voxLow(u.w):kind==='s'?u.w:kind==='n0'?u.n:kind==='n'?'And now, '+voxLow(u.n):kind==='n2'?'And now, again, '+voxLow(voxOne(u.n)):kind==='a1'?'Next, '+voxLow(u.a):'And then, '+voxLow(u.a))+tail}
// one sentence, it = {id, txt}: her recorded voice plays the file of that sentence; with no file to play, the device's own voice says its words
function voxSay(it,atOnce){if(!VOX.on)return;VOX.busy=true;VOX.u=it;VOX.dev=false;VOX.t0=performance.now();VOX.until=VOX.t0+45000;
  if(!(VOX.rec&&it.id)){voxDev(it,atOnce);return}
  const a=VOX.au||(VOX.au=new Audio()),url=VOX.DIR+it.id+'.mp3',kept=VOX.keep&&VOX.blob.get(it.id);let tries=0;
  const go=src=>{const t=++tries;a.onerror=()=>miss(t);a.src=src;try{const p=a.play();if(p&&p.catch)p.catch(()=>miss(t))}catch(_){miss(t)}},
    miss=t=>{if(VOX.u!==it||t!==tries)return;if(kept&&t===1){VOX.keep=false;go(url);return}      // a kept copy that does not play: the file itself is played, and no copy after
      if(!VOX.told){VOX.told=true;try{console.error('her recorded voice did not play: '+it.id)}catch(_){}}voxDev(it,atOnce)};
  a.onended=()=>{if(VOX.u===it)voxEnd()};go(kept||url)}
function voxDev(it,atOnce){if(!VOX.sp||!VOX.v){voxEnd();return}      // no voice on the device either: the sentence goes unsaid
  const S=speechSynthesis,parts=voxCut(it.txt),u=new SpeechSynthesisUtterance(parts.shift());VOX.q.unshift(...parts.map(t=>({txt:t})));u.voice=VOX.v;u.lang=VOX.v.lang;u.rate=.92;u.pitch=1;
  VOX.u=u;VOX.dev=true;VOX.t0=performance.now();VOX.until=VOX.t0+(u.text.split(/\s+/).length*.9+5)*1000;u.onend=u.onerror=()=>{if(VOX.u===u)voxEnd()};
  if(S.speaking||S.pending){S.cancel();if(atOnce)S.speak(u);else setTimeout(()=>{if(VOX.u===u)S.speak(u)},60)}else S.speak(u)}
function voxEnd(){const n=performance.now();VOX.busy=false;VOX.u=null;VOX.dev=false;if(VOX.q.length)VOX.pend={it:VOX.q.shift(),at:n+260};else VOX.nx=n+VOX.BR}
function voxStop(){if(VOX.au)try{VOX.au.pause()}catch(_){}if(VOX.sp)speechSynthesis.cancel();VOX.busy=false;VOX.u=null;VOX.dev=false}
// her recordings near the journey are fetched ahead, so that a sentence starts without a wait
function voxWarm(j){if(!VOX.rec||!window.fetch)return;for(let x=Math.max(0,j-1);x<Math.min(VU.length,j+4);x++){const ids=['s0','s','n','a1','a2'].map(k=>VU[x].q+'_'+k);if(VU[x].tail)ids.push(VU[x].q+'_t');
  for(const id of ids)if(!VOX.got.has(id)){VOX.got.add(id);fetch(VOX.DIR+id+'.mp3').then(r=>r.ok?r.blob():null).then(b=>{if(b)VOX.blob.set(id,URL.createObjectURL(b))}).catch(()=>{})}}}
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
  const u=VU[k],aside=kind[0]==='s'&&u.tail&&!VOX.tl.has(k),txt=voxLine(kind,k);VOX.key.add(u.k);if(k>VOX.ptr)VOX.ptr=k;
  VOX.q=VOX.rec?[{id:u.q+'_'+kind,txt:aside?txt.slice(0,txt.length-u.tail.length):txt}].concat(aside?[{id:u.q+'_t',txt:u.tail.trim()}]:[]):voxCut(txt).map(t=>({txt:t}));      // recorded: the sentence, and its aside as a file of its own
  VOX.log.push([kind,k,txt,VOX.q.length,j,performance.now(),VOX.q.map(x=>x.id||'').join(' ')]);if(VOX.log.length>300)VOX.log.shift();
  VOX.pend={it:VOX.q.shift(),at:performance.now()+(kind==='n'||kind==='n2'?180:kind==='a1'?140:0)}}      // a longer breath before the now, and before her aiming
function voxTick(){if(!VOX.on)return;const n=performance.now(),a=VOX.au;
  if(VOX.busy&&(n>VOX.until||(VOX.dev?n>VOX.t0+700&&!speechSynthesis.speaking&&!speechSynthesis.pending:n>VOX.t0+700&&a&&a.ended)))voxEnd();      // a device that does not say when a sentence has ended
  const j=VUat[sim.capIx(st.t)],end=st.t>=sim.T-1e-6;if(j!==VOX.row){VOX.row=j;VOX.rowAt=n;voxWarm(j)}
  if(VOX.busy)return;
  if(VOX.pend){if(n>=VOX.pend.at){const p=VOX.pend;VOX.pend=null;voxSay(p.it)}return}
  if(VOX.P){if(n>=VOX.nx)voxNext(j,end);return}
  if(n<VOX.free||n<VOX.rowAt+VOX.BEAT||!(st.playing||end))return;      // the between is kept; with the film held she holds too
  if(VOX.n&&!(j>VOX.ptr&&voxNew(j,end)))return;      // some journey between her passages: it has passed her prior ending, and brings a new thing
  VOX.P={ph:VOX.n?0:1,ns:0,na:0};VOX.n++;voxNext(j,end)}
function voxReset(){VOX.key.clear();VOX.tl.clear();VOX.q.length=0;VOX.ptr=-1;VOX.n=0;VOX.P=null;VOX.pend=null;VOX.free=0;VOX.nx=0;VOX.row=-1}
function voxSeek(){if(!VOX||!VOX.on)return;voxReset();voxStop()}
function voxOn(v,quiet){VOX.on=!!v;voxLab();voxReset();voxStop();if(!VOX.on)return;const j=VUat[sim.capIx(st.t)];voxWarm(j);
  if(quiet){      // from a lesson's button: the press lets her speak later, and her first passage opens a beat after the film opens there
    if(VOX.rec){const a=VOX.au||(VOX.au=new Audio());a.onended=a.onerror=null;a.src=VOX.DIR+'hush.mp3';try{const p=a.play();if(p&&p.catch)p.catch(()=>{})}catch(_){}}
    else if(VOX.sp){const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}}
  else{VOX.P={ph:1,ns:0,na:0};VOX.n=1;voxNext(j,st.t>=sim.T-1e-6);if(VOX.pend){const p=VOX.pend;VOX.pend=null;voxSay(p.it,1)}}}      // from the chip: what she does now, at once, then her two next thens
$('vox').onclick=()=>voxOn(!VOX.on);$('voxsel').onchange=()=>voxChoose($('voxsel').value);$('voxtry').onclick=()=>{voxChoose($('voxsel').value);voxOn(true)};
VOX.v=voxPick();if(VOX.sp)speechSynthesis.onvoiceschanged=()=>{if(!VOX.on)VOX.v=voxPick();voxLab();voxFill()};voxLab();voxFill();
