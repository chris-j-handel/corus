// the side-by-side view: touches on the coil and the score, the web's own touches, Next, leaving the view, lesson twelve
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const out=[];const ok=(name,cond,extra)=>{out.push((cond?'ok   ':'FAIL ')+name+(extra!==undefined?' '+JSON.stringify(extra):''))};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const errs=[];
 const open=async(w,h)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await c.newPage();
  p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(350);return p};
 const state=p=>p.evaluate(()=>{const W=window.__web;return{view:W.st.view,t:+W.st.t.toFixed(2),playing:W.st.playing,nb:W.st.nowbox,touch:W.st.touch?W.st.touch.no:null,pick:W.tg.S.pick,tch:document.getElementById('nbt').hidden?null:[...document.querySelectorAll('#nbt .r')].filter(r=>!r.hidden).map(r=>r.textContent.replace(/\s+/g,' ').trim().slice(0,40))}});
 const at=(p,kind,m)=>p.evaluate(([kind,m])=>{const W=window.__web,H=W.tg.S.hit,r=document.getElementById('cv').getBoundingClientRect();
   if(kind==='coil'){const c=H.coil;return[r.left+c.cx+c.k*W.tg.co.x[m],r.top+c.cy-c.k*W.tg.co.y[m]]}
   const q=H.score;return[r.left+q.x0+m/440*(q.x1-q.x0),r.top+(q.top+q.bot)/2]},[kind,m]);
 // ---- desktop, now box on
 let p=await open(1100,800);
 await p.selectOption('#view','tog');await p.evaluate(()=>{window.__web.seek(452);window.__web.st.playing=false});await p.waitForTimeout(300);
 let s=await state(p);ok('view is side by side, paused at 452',s.view==='tog'&&!s.playing,s.t);
 let q=await at(p,'coil',100);await p.mouse.move(q[0],q[1]);await p.waitForTimeout(80);
 ok('pointer over a laid number on the coil',await p.evaluate(()=>document.getElementById('cv').style.cursor)==='pointer');
 await p.mouse.click(q[0],q[1]);await p.waitForTimeout(200);s=await state(p);ok('touch 100 on the coil',s.touch===100,s.tch);
 await p.screenshot({path:'/home/claude/orbweb_test/shots_tog/ui_touch100.png'});
 await p.mouse.click(q[0],q[1]);await p.waitForTimeout(150);s=await state(p);ok('the same touch again clears it',s.touch===null);
 q=await at(p,'score',60);await p.mouse.click(q[0],q[1]);await p.waitForTimeout(200);s=await state(p);ok('touch on the score at 60 lands within one now of it',Math.abs(s.touch-60)<=1,s.touch);
 q=await at(p,'coil',0);await p.mouse.click(q[0],q[1]);await p.waitForTimeout(200);s=await state(p);ok('touch 0 at the middle of the coil',s.touch===0,s.tch);
 q=await at(p,'coil',300);await p.mouse.move(q[0],q[1]);await p.waitForTimeout(80);
 ok('no pointer over a number not yet laid',await p.evaluate(()=>document.getElementById('cv').style.cursor)==='');
 await p.mouse.click(q[0],q[1]);await p.waitForTimeout(150);s=await state(p);ok('a number not yet laid clears the touch',s.touch===null);
 // the web's own touch still works in its pane; the place where the close-up sits in other views does not change the view
 q=await p.evaluate(()=>{const W=window.__web,c=W.cam(),r=document.getElementById('cv').getBoundingClientRect(),th=W.sim.cross[80].th;return[r.left+c.ox+(th.a[0]+th.b[0])/2*c.sc,r.top+c.oy+(th.a[1]+th.b[1])/2*c.sc]});
 await p.mouse.click(q[0],q[1]);await p.waitForTimeout(200);s=await state(p);ok('touch on the web in its pane',s.touch===79||s.touch===80,s.touch);
 q=await p.evaluate(()=>{const r=document.getElementById('cv').getBoundingClientRect();return[r.left+40,r.bottom-40]});
 await p.mouse.click(q[0],q[1]);await p.waitForTimeout(150);s=await state(p);ok('a click at the lower left keeps the view',s.view==='tog');
 // run for a moment
 await p.evaluate(()=>{window.__web.seek(660);window.__web.st.playing=true});await p.selectOption('#spd','16').catch(()=>{});await p.waitForTimeout(1500);s=await state(p);ok('runs through the web at work',s.t>670,s.t);
 await p.evaluate(()=>{window.__web.st.playing=false});
 // leaving: the story box and the Sound button go back where they were
 const chip=()=>p.evaluate(()=>{const g=id=>{const e=document.getElementById(id),r=e.getBoundingClientRect(),c=document.getElementById('cv').getBoundingClientRect();return e.hidden||getComputedStyle(e).display==='none'?null:[Math.round(r.left-c.left),Math.round(r.top-c.top),Math.round(r.width),Math.round(r.height)]};
   return{snd:g('snd'),sty:g('sty'),styo:g('styo'),tgn:g('tgn'),tf:document.getElementById('styl').style.transform,cls:document.getElementById('cvw').className}});
 await p.selectOption('#view','web');await p.waitForTimeout(300);const before=await chip();
 await p.selectOption('#view','tog');await p.waitForTimeout(300);const inside=await chip();
 await p.selectOption('#view','web');await p.waitForTimeout(300);const after=await chip();
 ok('inside: story hidden, Sound at the top left',inside.sty===null&&inside.styo===null&&inside.snd[0]===12&&inside.snd[1]===12,inside);
 ok('after leaving: story box, Sound button and story roll as before',JSON.stringify(before)===JSON.stringify(after)&&after.cls===''&&/translateY\(-?[\d.]+px\)/.test(after.tf),after);
 // lesson twelve
 await p.selectOption('#view','lessons');await p.waitForTimeout(200);
 const nL=await p.evaluate(()=>document.querySelectorAll('#less ol>li').length);ok('seventeen lessons',nL===17,nL);
 await p.click('#less ol>li:nth-child(12) button');await p.waitForTimeout(400);s=await state(p);ok('lesson twelve opens the view at the start of the count, playing, now box on',s.view==='tog'&&s.playing&&s.nb&&s.t>=319&&s.t<335,s);
 await p.evaluate(()=>{window.__web.st.playing=false});
 ok('lesson heading carries no number',await p.evaluate(()=>document.querySelector('#less h2').textContent)==='Things to watch, in order');
 await p.close();
 // ---- one picture at a time: Next
 p=await open(900,600);await p.selectOption('#view','tog');await p.evaluate(()=>{window.__web.seek(452);window.__web.st.playing=false});await p.waitForTimeout(300);
 const kinds=[];for(let i=0;i<4;i++){kinds.push(await p.evaluate(()=>[window.__web.tg.S.pick,Object.keys(window.__web.tg.S.hit).join('+')]));await p.screenshot({path:'/home/claude/orbweb_test/shots_tog/ui_next'+i+'.png'});await p.click('#tgn');await p.waitForTimeout(200)}
 ok('Next goes coil, tube, score, coil',JSON.stringify(kinds)==='[[0,"coil"],[1,""],[2,"score"],[0,"coil"]]',kinds);
 const nb=await p.evaluate(()=>{const e=document.getElementById('tgn'),r=e.getBoundingClientRect();return{h:Math.round(r.height),w:Math.round(r.width),name:e.getAttribute('aria-label'),text:e.textContent}});ok('Next is a 44 px button with a name',nb.h>=44&&nb.w>=44&&nb.name==='Next picture',nb);
 await p.focus('#tgn');await p.keyboard.press('Enter');await p.waitForTimeout(150);ok('Next works from the keyboard',await p.evaluate(()=>window.__web.tg.S.pick)===2);
 await p.selectOption('#view','web');await p.waitForTimeout(200);ok('Next is gone outside the view',await p.evaluate(()=>document.getElementById('tgn').hidden)===true);
 await p.close();
 // ---- a narrow window: lesson twelve leaves the now box as it is
 p=await open(400,800);await p.selectOption('#view','lessons');await p.waitForTimeout(200);await p.click('#less ol>li:nth-child(12) button');await p.waitForTimeout(400);s=await state(p);
 ok('narrow: lesson twelve opens the view without forcing the now box',s.view==='tog'&&s.nb===false,s);
 await p.selectOption('#view','lessons');await p.waitForTimeout(200);await p.click('#less ol>li:nth-child(5) button');await p.waitForTimeout(400);s=await state(p);ok('narrow: lesson five behaves as before (web view, now box on)',s.view==='web'&&s.nb===true,s);
 await p.close();
 console.log(out.join('\n'));console.log(errs.length?'ERRORS '+JSON.stringify(errs.slice(0,4)):'no errors');console.log(out.some(l=>l.startsWith('FAIL'))?'SOME FAILED':'all passed');await b.close()})();
