// the Sound chip: clear of the story box and the story chip at every window, with the story shown and hidden; screenshots
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const out={};
  for(const [W,H] of [[1100,800],[1200,657],[1440,900],[1000,700],[860,800],[720,900],[640,800],[400,800],[360,740]]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto('http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    const probe=()=>pg.evaluate(()=>{const g=id=>document.getElementById(id),r=e=>e.getBoundingClientRect(),hit=(a,b)=>!(a.right<=b.left||b.right<=a.left||a.bottom<=b.top||b.bottom<=a.top);
      const s=r(g('snd')),c=r(g('cv')),sty=g('sty'),styo=g('styo');
      return{inCanvas:s.left>=c.left&&s.right<=c.right&&s.top>=c.top&&s.bottom<=c.bottom,story:!sty.hidden,hitStory:!sty.hidden&&hit(s,r(sty)),hitChip:!styo.hidden&&hit(s,r(styo)),font:getComputedStyle(g('snd')).fontSize,
        top:document.elementFromPoint(s.left+s.width/2,s.top+s.height/2).id}});
    const a=await probe();
    await pg.evaluate(()=>{const s=document.getElementById('sty');(s.hidden?document.getElementById('styo'):document.getElementById('styc')).click()});await pg.waitForTimeout(150);
    const c=await probe();
    out[W+'x'+H]=[a,c];
    await pg.evaluate(()=>{__web.st.playing=false;__web.seek(520);__web.draw()});await pg.waitForTimeout(150);
    if([1100,1200,400].includes(W))await pg.screenshot({path:`/home/claude/orbweb_test/chip_${W}.jpg`,type:'jpeg',quality:88});
    // covered by the overlays
    await pg.selectOption('#view','lessons');await pg.waitForTimeout(100);
    out[W+'x'+H].push(await pg.evaluate(()=>{const s=document.getElementById('snd').getBoundingClientRect();const e=document.elementFromPoint(s.left+s.width/2,s.top+s.height/2);return e?e.closest('#less')?'covered by lessons':e.id||e.tagName:'none'}));
    await pg.close()}
  for(const k in out)console.log(k,JSON.stringify(out[k]));
  await b.close();
})();
