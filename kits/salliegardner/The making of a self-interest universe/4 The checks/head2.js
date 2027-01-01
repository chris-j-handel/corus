const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [W,H] of [[640,800],[520,800],[430,900],[400,800],[390,664],[375,700],[360,740],[340,700]]){const pg=await b.newPage({viewport:{width:W,height:H}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await pg.goto('http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});await pg.waitForTimeout(350);
    const v=await pg.evaluate(()=>{const g=id=>document.getElementById(id),hh=e=>Math.round(e.getBoundingClientRect().height),h1=document.querySelector('h1'),cs=getComputedStyle(h1);const lines=e=>Math.round(e.getBoundingClientRect().height/parseFloat(getComputedStyle(e).lineHeight));
      return{head:hh(document.querySelector('header')),tbox:hh(g('tbox')),h1:[cs.fontSize,lines(h1),cs.fontFamily.slice(0,28)],sub:lines(g('sub')),top:hh(document.querySelector('header .top')),cap:hh(g('cap')),cv:hh(g('cv')),over:document.documentElement.scrollWidth>innerWidth}});
    console.log(W+'x'+H,JSON.stringify(v));await pg.close()}
  await b.close()})();
