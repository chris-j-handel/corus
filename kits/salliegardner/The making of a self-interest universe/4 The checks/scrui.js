// the Script view: a touched line takes the film there, the keys walk it, the list follows the film and lets go when it has caught up, leaving restores the rest
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const out=[];const ok=(name,cond,extra)=>{out.push((cond?'ok   ':'FAIL ')+name+(extra!==undefined?' '+JSON.stringify(extra):''))};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const errs=[];
 const c=await b.newContext({viewport:{width:1100,height:800},deviceScaleFactor:1});const p=await c.newPage();
 p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
 await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
 await p.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(350);
 const S=()=>p.evaluate(()=>{const W=window.__web,C=W.sc,ol=document.getElementById('scl'),on=ol.querySelector('li.on'),o=ol.getBoundingClientRect(),a=on&&on.getBoundingClientRect();
   return{view:W.st.view,t:+W.st.t.toFixed(3),playing:W.st.playing,i:C.i,on:on?on.textContent.slice(0,40):null,onId:on&&on.id,act:ol.getAttribute('aria-activedescendant'),sel:on&&on.getAttribute('aria-selected'),nSel:ol.querySelectorAll('[aria-selected]').length,
     top:Math.round(ol.scrollTop),mid:a?Math.round((a.top+a.height/2)-(o.top+o.height/2)):null,goal:C.goal,now:W.sim.nowAt(W.st.t).n,touch:W.st.touch?W.st.touch.no:null,nbH:document.getElementById('nbh2').textContent}});
 const rowOf=(pred)=>p.evaluate(src=>{const f=new Function('r','return '+src);return window.__web.sc.rows.findIndex(r=>f(r))},pred);
 const clickRow=async k=>{await p.evaluate(k=>window.__web.sc.els[k].scrollIntoView({block:'center'}),k);await p.waitForTimeout(80);await p.click('#scr'+k);await p.waitForTimeout(350)};
 const tOf=k=>p.evaluate(k=>window.__web.sc.rows[k].t,k);
 await p.selectOption('#view','scr');await p.evaluate(()=>{window.__web.seek(452);window.__web.st.playing=false});await p.waitForTimeout(400);
 let s=await S();ok('opens with the now lit in the middle',s.view==='scr'&&s.on.startsWith('134')&&Math.abs(s.mid)<=3&&s.goal===null,[s.on,s.mid]);
 ok('the lit line is the listbox\u2019s active option, and the only one selected',s.act===s.onId&&s.sel==='true'&&s.nSel===1,[s.act,s.nSel]);
 // a touched scene
 let k=await rowOf('r.k===4&&r.n===140'),t=await tOf(k);await clickRow(k);s=await S();
 ok('touching scene 140 takes the film to its stitch, still paused',Math.abs(s.t-(t+.02))<.002&&!s.playing&&s.on.startsWith('140')&&s.now===140&&/140/.test(s.nbH),[s.t,s.on,s.nbH]);
 ok('and the list settles with it in the middle',Math.abs(s.mid)<=3&&s.goal===null,s.mid);
 // a lesson line: the film goes to the lesson's own moment and that line stays lit
 k=await rowOf('r.k===2&&r.txt.indexOf("Lesson 5")===0');await clickRow(k);s=await S();ok('touching Lesson 5 goes to its moment and keeps that line lit',Math.abs(s.t-403)<.002&&/^Lesson 5/.test(s.on),[s.t,s.on]);
 k=await rowOf('r.k===2&&r.txt.indexOf("Lesson 11")===0');await clickRow(k);s=await S();ok('of two lessons at one moment the touched one is lit',/^Lesson 11/.test(s.on)&&Math.abs(s.t-319.2)<.002,[s.t,s.on]);
 // a heading, her line, a fly
 k=await rowOf('r.k===0&&r.txt==="First spiral"');t=await tOf(k);await clickRow(k);s=await S();ok('touching a heading goes to the start of its stage',Math.abs(s.t-(t+.02))<.002&&/^First spiral/i.test(s.on),[s.t,s.on]);
 k=await rowOf('r.k===3&&/second fly/.test(r.txt)');t=await tOf(k);await clickRow(k);s=await S();ok('touching the second fly goes to its landing',Math.abs(s.t-(t+.02))<.002&&/second fly/.test(s.on),[s.t,s.on]);
 // keys
 await p.evaluate(()=>{window.__web.seek(452)});await p.waitForTimeout(300);await p.focus('#scl');
 await p.keyboard.press('ArrowDown');await p.waitForTimeout(250);s=await S();ok('arrow down moves one line on',s.on.startsWith('135'),s.on);
 await p.keyboard.press('ArrowUp');await p.keyboard.press('ArrowUp');await p.waitForTimeout(250);s=await S();ok('arrow up twice moves two lines back',s.on.startsWith('133'),s.on);
 await p.keyboard.press('PageDown');await p.waitForTimeout(250);s=await S();ok('page down moves ten lines on',s.on.startsWith('143'),s.on);
 await p.keyboard.press('End');await p.waitForTimeout(300);s=await S();ok('End goes to the last line',s.i===(+(process.env.ORB_ROWS||527)-1)&&s.t>700,[s.i,s.t,s.on]);
 await p.keyboard.press('Home');await p.waitForTimeout(300);s=await S();ok('Home goes to the first line',s.i===0&&s.t<.1&&/^First line/i.test(s.on),[s.i,s.t,s.on]);
 await p.keyboard.press(' ');await p.waitForTimeout(250);s=await S();ok('space still plays and pauses with the list in focus',s.playing===true);await p.keyboard.press(' ');await p.waitForTimeout(100);
 // following the film
 await p.evaluate(()=>{window.__web.seek(318)});await p.selectOption('#spd','4');await p.evaluate(()=>{window.__web.st.playing=true});
 const seen=[];for(let n=0;n<6;n++){await p.waitForTimeout(400);const q=await S();seen.push([q.i,q.top,q.mid])}
 await p.evaluate(()=>{window.__web.st.playing=false});await p.waitForTimeout(500);s=await S();
 ok('while it plays the lit line moves on and the list follows',seen[5][0]>seen[0][0]+5&&seen[5][1]>seen[0][1]+60,seen.map(x=>x.join('/')));
 ok('the lit line stays near the middle while the list glides',seen.every(x=>Math.abs(x[2])<70),seen.map(x=>x[2]));
 ok('paused, the list settles on the lit line and lets go',Math.abs(s.mid)<=3&&s.goal===null,[s.mid,s.goal]);
 // the reader's own scrolling is left alone while the film waits
 await p.evaluate(()=>{document.getElementById('scl').scrollTop+=400});await p.waitForTimeout(600);const s2=await S();ok('scrolled by hand while paused, the list stays where it was put',Math.abs(s2.top-(s.top+400))<=2,[s.top,s2.top]);
 await p.keyboard.press('ArrowDown');await p.waitForTimeout(400);const s3=await S();ok('and the next step brings the lit line back to the middle',Math.abs(s3.mid)<=3,s3.mid);
 // the web's own touch, and the lower-left corner
 await p.evaluate(()=>{window.__web.seek(452)});await p.waitForTimeout(250);
 let q=await p.evaluate(()=>{const W=window.__web,c=W.cam(),r=document.getElementById('cv').getBoundingClientRect(),th=W.sim.cross[80].th;return[r.left+c.ox+(th.a[0]+th.b[0])/2*c.sc,r.top+c.oy+(th.a[1]+th.b[1])/2*c.sc]});
 await p.mouse.click(q[0],q[1]);await p.waitForTimeout(200);s=await S();ok('a touch on the web still works beside the script',s.touch===79||s.touch===80,s.touch);
 q=await p.evaluate(()=>{const r=document.getElementById('cv').getBoundingClientRect();return[r.left+40,r.bottom-40]});await p.mouse.click(q[0],q[1]);await p.waitForTimeout(150);s=await S();ok('a click at the lower left keeps the view',s.view==='scr');
 // leaving
 const chip=()=>p.evaluate(()=>{const g=id=>{const e=document.getElementById(id),r=e.getBoundingClientRect(),c=document.getElementById('cv').getBoundingClientRect();return e.hidden||getComputedStyle(e).display==='none'?null:[Math.round(r.left-c.left),Math.round(r.top-c.top),Math.round(r.width),Math.round(r.height)]};
   return{snd:g('snd'),sty:g('sty'),styo:g('styo'),tgn:g('tgn'),scp:g('scp'),cls:document.getElementById('cvw').className,lab:document.getElementById('cv').getAttribute('aria-label').slice(0,60)}});
 const inside=await chip();await p.selectOption('#view','web');await p.waitForTimeout(300);const web1=await chip();
 await p.selectOption('#view','scr');await p.waitForTimeout(300);const again=await chip();await p.selectOption('#view','tog');await p.waitForTimeout(300);const tog=await chip();await p.selectOption('#view','web');await p.waitForTimeout(300);const web2=await chip();
 ok('inside: the script shows, the story box does not, Sound sits at the top left',!!inside.scp&&!inside.sty&&!inside.styo&&inside.snd[0]===12&&inside.snd[1]===12&&/script/.test(inside.lab),inside);
 ok('back in the whole web: no script, story and Sound as before',!web1.scp&&web1.cls===''&&JSON.stringify(web1)===JSON.stringify(web2)&&/^Animation of a spider/.test(web1.lab),web1);
 ok('entering again shows it again; Side by side shows no script',!!again.scp&&!tog.scp&&tog.cls==='tg',[again.scp,tog.scp]);
 s=await S();
 await p.selectOption('#view','scr');await p.waitForTimeout(350);s=await S();ok('coming back, the lit line is in the middle at once',Math.abs(s.mid)<=3,s.mid);
 console.log(out.join('\n'));console.log(errs.length?'ERRORS '+JSON.stringify(errs.slice(0,4)):'no errors');console.log(out.some(l=>l.startsWith('FAIL'))?'SOME FAILED':'all passed');await b.close()})();
