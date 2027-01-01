// header and canvas sizes across window widths, new page against the page before; node head.js
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const sizes=[[1440,900],[1200,657],[1100,800],[1000,700],[860,800],[720,900],[640,800],[600,800],[565,800],[540,800],[520,800],[500,800],[480,800],[460,800],[430,900],[400,800],[390,664],[375,700],[360,740],[340,700]];
  const get=async(url,W,H)=>{const pg=await b.newPage({viewport:{width:W,height:H}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await pg.goto(url,{waitUntil:'domcontentloaded'});await pg.waitForTimeout(350);
    const v=await pg.evaluate(()=>{const g=id=>document.getElementById(id),r=e=>{const q=e.getBoundingClientRect();return[Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]},hit=(a,b)=>!(a[0]+a[2]<=b[0]||b[0]+b[2]<=a[0]||a[1]+a[3]<=b[1]||b[1]+b[3]<=a[1]);
      const s=g('snd'),o={head:Math.round(document.querySelector('header').getBoundingClientRect().height),cv:r(g('cv')).slice(2),docW:document.documentElement.scrollWidth};
      if(s){const q=r(s);o.snd=q;const rng=document.createRange();const tx=e=>{rng.selectNodeContents(e);const k=rng.getBoundingClientRect();return[Math.round(k.left),Math.round(k.top),Math.round(k.width),Math.round(k.height)]};
        o.hits=['stgn','sub','src','cap'].filter(id=>hit(q,tx(g(id)))).concat(hit(q,tx(document.querySelector('h1')))?['h1']:[])}
      return o});await pg.close();return v};
  for(const [W,H] of sizes){const n=await get('http://127.0.0.1:8765/index.html',W,H),o=await get('http://127.0.0.1:8766/index.html',W,H);
    console.log(`${W}x${H}`,'header',o.head,'->',n.head,'| canvas',o.cv.join('x'),'->',n.cv.join('x'),n.cv.join()===o.cv.join()?'same':'CHANGED','| sound',n.snd.join(','),'| touches',n.hits.join(' ')||'nothing','| docW',n.docW)}
  await b.close();
})();
