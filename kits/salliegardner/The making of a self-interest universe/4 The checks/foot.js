// footer and canvas sizes at several windows; node foot.js [url]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const out={};
  for(const [W,H] of [[1100,800],[1200,657],[1440,900],[1000,700],[860,800],[720,900],[640,800],[400,800],[360,740]]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(process.argv[2]||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    out[W+'x'+H]=await pg.evaluate(()=>{const g=id=>document.getElementById(id),r=e=>{const q=e.getBoundingClientRect();return[Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]};
      const f=document.querySelector('footer'),btn=[...f.querySelectorAll('.row>*')].map(e=>(e.id||e.querySelector('select,button')?.id||e.tagName)+':'+r(e).slice(0,3).join(','));
      return{canvas:r(g('cv')).slice(2),footer:r(f)[3],snd:g('snd')?r(g('snd')):null,stat:r(g('stat')),rows:[...new Set([...f.querySelectorAll('.row>*')].map(e=>Math.round(e.getBoundingClientRect().top)))].length,docW:document.documentElement.scrollWidth}});
    if(W===400||W===360||W===720)await pg.screenshot({path:`/home/claude/orbweb_test/foot_${W}.jpg`,type:'jpeg',quality:88});
    await pg.close()}
  console.log(JSON.stringify(out));
  await b.close();
})();
