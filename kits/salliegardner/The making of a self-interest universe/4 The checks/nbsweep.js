// sweep every stitch of the film: no clipped text in the rows, diamond numbers inside the box and not overlapping
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const W=+(process.argv[2]||1100),H=+(process.argv[3]||800);
  const pg=await b.newPage({viewport:{width:W,height:H}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(500);
  const r=await pg.evaluate(()=>{const s=__web.sim,g=id=>document.getElementById(id);__web.st.playing=false;
    const marks=s.stitches.concat(s.prey.map(P=>P.tHit+.2),s.prey.map(P=>P.tHit+3)).sort((a,b)=>a-b);
    let clipped=0,out=0,ovl=0,worst=[],maxH=0,nowSeq=[],bad=[];const svg=g('nbd').getBoundingClientRect();
    const texts=[g('nbc'),...[0,1,2,3,4,5].map(i=>g('nb'+i))];
    for(const m of marks){__web.seek(m+.02);__web.draw();
      const c=[...document.querySelectorAll('#nb .r:not([hidden]) small, #nb .r:not([hidden]) .f, #nb .r:not([hidden]) .l')].filter(e=>e.scrollWidth>e.clientWidth+1);
      if(c.length){clipped++;if(worst.length<5)worst.push([m.toFixed(1),c[0].textContent])}
      const bs=texts.filter(e=>e.textContent!=='').map(e=>e.getBoundingClientRect());
      for(const q of bs)if(q.left<svg.left-.5||q.right>svg.right+.5||q.top<svg.top-.5||q.bottom>svg.bottom+.5){out++;break}
      let o=0;for(let i=0;i<bs.length;i++)for(let j=i+1;j<bs.length;j++){const A=bs[i],B=bs[j];if(A.left<B.right-1&&B.left<A.right-1&&A.top<B.bottom-2&&B.top<A.bottom-2)o++}
      if(o){ovl++;if(bad.length<6)bad.push([m.toFixed(1),g('nbh2').textContent,g('nbg').getAttribute('transform')])}
      maxH=Math.max(maxH,g('nbr').getBoundingClientRect().bottom-g('nb').getBoundingClientRect().top+g('nb').scrollTop);
      nowSeq.push(s.nowAt(m+.02).n)}
    // the now goes up by one or stays (U-turn) within a stage
    let jumps=0;for(let i=1;i<s.stitches.length;i++){const a=s.nowAt(s.stitches[i-1]+.001),b2=s.nowAt(s.stitches[i]+.001);if(s.stageAt(s.stitches[i-1]+.001).id===s.stageAt(s.stitches[i]+.001).id&&!(b2.n-a.n===1||(b2.n===a.n&&b2.turn)))jumps++}
    const gaps=[];for(let i=1;i<s.stitches.length;i++)gaps.push(s.stitches[i]-s.stitches[i-1]);
    return{marks:marks.length,clipped,worst,out,ovl,bad,rowsBottom:Math.round(maxH),panelH:g('nb').clientHeight,jumps,minGap:Math.min(...gaps).toFixed(3),
      perStage:s.stages.map(S=>[S.id,s.nowAt(S.t+1e-3).n,s.nowEnd(S.t+1e-3),s.stitches.filter(x=>x>S.t-1e-6&&x<=S.t1-1e-6).length])}});
  console.log(JSON.stringify(r));console.log(errs.length?errs.join('\n'):'no errors');
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
