// Sound: off by default with no audio set up; the switch, stitches while playing, held rows on step and touch, the fly and the run,
// lesson eleven, and an off-line render of some rows to check which tones sound and how loud. node snd.js
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--autoplay-policy=document-user-activation-required']});
  const pg=await b.newPage({viewport:{width:1100,height:800}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));pg.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_/.test(m.text()))errs.push('CONSOLE '+m.text())});
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(700);
  const S=()=>pg.evaluate(()=>{const s=__web.snd.S;return{on:s.on,ctx:s.ctx?s.ctx.state:null,pressed:document.getElementById('snd').getAttribute('aria-pressed'),held:s.held.length,n:s.n,chords:s.chords,tones:s.tones,t:+__web.st.t.toFixed(2),playing:__web.st.playing}});
  const out={};
  out.start=await S();
  // playing with sound off: nothing is set up, nothing sounds
  await pg.evaluate(()=>{__web.seek(330);__web.st.playing=true});await pg.waitForTimeout(600);out.offPlaying=await S();
  out.lifts=await pg.evaluate(()=>[0,1,2,3,5,7,54,55,109,110,219,220,439,440].map(m=>[m,__web.snd.lift(m)]));
  out.rows=await pg.evaluate(()=>[0,6,92,220,440].map(n=>[n,__web.snd.row(n).map(v=>v[0]+'@'+v[3])]));
  // switch on while the film runs in the sticky spiral
  await pg.click('#snd');await pg.waitForTimeout(400);out.on=await S();
  await pg.waitForTimeout(1500);out.afterRun=await S();
  // pause, then step: the row is held; step again: the row changes
  await pg.click('#play');await pg.waitForTimeout(150);out.paused=await S();
  await pg.click('#nbf');await pg.waitForTimeout(200);out.step1=await S();out.step1now=await pg.evaluate(()=>document.getElementById('nbh2').textContent);
  await pg.click('#nbf');await pg.waitForTimeout(200);out.step2=await S();out.step2now=await pg.evaluate(()=>document.getElementById('nbh2').textContent);
  await pg.click('#nbb');await pg.waitForTimeout(200);out.back=await S();
  // touch a thread of the finished web
  await pg.evaluate(()=>{__web.st.playing=false;__web.seek(698.5);__web.draw()});await pg.waitForTimeout(100);
  const p=await pg.evaluate(()=>{const c=__web.sim.cross[137],th=c.th,cam=__web.cam(),r=document.getElementById('cv').getBoundingClientRect();
    const x=th.a[0]+(th.b[0]-th.a[0])*.8,y=th.a[1]+(th.b[1]-th.a[1])*.8;return[r.left+cam.ox+x*cam.sc,r.top+cam.oy+y*cam.sc]});
  await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(200);out.touch=await S();out.touchNo=await pg.evaluate(()=>__web.st.touch&&__web.st.touch.no);
  await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(200);out.touchCleared=await S();
  // the first fly and her run out and back, at 2x
  const c0=(await S()).chords;
  await pg.evaluate(()=>{__web.seek(667.5);__web.st.speed='2';__web.st.playing=true});await pg.waitForTimeout(6500);out.strike=await S();out.strikeChords=out.strike.chords-c0;
  // a fast run at 16x right through the sticky spiral: no errors, sound thinned
  const c1=(await S()).chords;
  await pg.evaluate(()=>{__web.seek(400);__web.st.speed='16';__web.st.playing=true});await pg.waitForTimeout(2500);out.fast=await S();out.fastChords=out.fast.chords-c1;
  // switch off
  await pg.click('#snd');await pg.waitForTimeout(150);await pg.click('#snd');await pg.waitForTimeout(250);out.off=await S();      // struck -> held -> off
  const c2=out.off.chords;await pg.waitForTimeout(800);out.offStill=(await S()).chords-c2;
  // lesson eleven turns it on and opens the count
  await pg.selectOption('#view','lessons');await pg.waitForTimeout(150);
  await pg.evaluate(()=>{document.querySelector('#less ol>li:nth-child(11) button').scrollIntoView();});
  await pg.click('#less ol>li:nth-child(11) button');await pg.waitForTimeout(500);out.lesson=await S();
  out.lessonView=await pg.evaluate(()=>[__web.st.view,document.getElementById('less').hidden,document.getElementById('stgn').textContent]);
  await pg.evaluate(()=>{__web.st.speed='auto'});await pg.waitForTimeout(4500);out.lessonAfter=await S();
  // off-line render of whole rows, held: peak level and the level at each expected tone
  out.render=await pg.evaluate(async()=>{const res=[];
    for(const n of [0,6,79,92,220,330,440]){const sr=22050,len=sr*3,c=new OfflineAudioContext(2,len,sr),g=c.createGain();g.connect(c.destination);
      const row=__web.snd.row(n);for(const[m,gn,p]of row)__web.snd.voice(c,g,m,gn,p,.05,2.6,true);
      const buf=await c.startRendering(),L=buf.getChannelData(0),R=buf.getChannelData(1);let pk=0,sq=0;for(let i=0;i<len;i++){const v=Math.max(Math.abs(L[i]),Math.abs(R[i]));if(v>pk)pk=v;sq+=(L[i]*L[i]+R[i]*R[i])/2}
      // level at a frequency over the steady second (mono sum), by direct correlation
      const lev=f=>{let re=0,im=0;const i0=sr*.5|0,i1=sr*1.5|0;for(let i=i0;i<i1;i++){const x=(L[i]+R[i])/2,w=2*Math.PI*f*i/sr;re+=x*Math.cos(w);im+=x*Math.sin(w)}return 2*Math.hypot(re,im)/(i1-i0)};
      const want=[...new Set(row.map(v=>__web.snd.lift(v[0])))].sort((a,b)=>a-b);
      res.push({n,tones:row.map(v=>v[0]),hz:want,levels:want.map(f=>+lev(f).toFixed(3)),stray:+Math.max(lev(97),lev(303),lev(471)).toFixed(4),peak:+pk.toFixed(3),rms:+Math.sqrt(sq/len).toFixed(3)})}
    return res});
  out.errs=errs;
  console.log(JSON.stringify(out,null,1));
  await b.close();
})();
