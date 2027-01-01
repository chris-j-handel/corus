const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage();
  await pg.setContent('<canvas id=c></canvas>');
  const rows=JSON.parse(fs.readFileSync('/home/claude/orbweb_build/nb2.json','utf8'));
  const r=await pg.evaluate(rows=>{
    const x=document.getElementById('c').getContext('2d');
    const w=(s,f)=>{x.font=f;return x.measureText(s).width};
    const F='400 13px Inter',B='600 15px Inter';
    let mn=0,mns='',mf=0,mfs='',hist={};
    const nameW=[];
    for(const d of rows){const a=w(d[2],F);nameW.push(a);if(a>mn){mn=a;mns=d[2]}const f=w(d[1],F);if(f>mf){mf=f;mfs=d[1]}}
    const labels=['Two before','One before','One after','Two after','Far side with 440','Radius from the waist','Far side with 120','Far side, 440','From the waist','Far side, 120','A fly touches'];
    const head=rows.map(d=>[d[0],d[1],d[2]].filter(v=>v).join(' · '));
    let mh=0,mhs='';for(const h of head){const a=w(h,F);if(a>mh){mh=a;mhs=h}}
    return{font:document.fonts.check('13px Inter'),maxName:[mn,mns],maxForm:[mf,mfs],labels:labels.map(l=>[l,+w(l,F).toFixed(1)]),num:+w('440',B).toFixed(1),prime:+w('prime',F).toFixed(1),
      over200:nameW.filter(v=>v>200).length,over210:nameW.filter(v=>v>210).length,over220:nameW.filter(v=>v>220).length,over230:nameW.filter(v=>v>230).length,maxHead:[mh,mhs],
      why:Math.max(...rows.map(d=>w(d[12],F))),casc:Math.max(...rows.map(d=>w(d[13],F)))}
  },rows);
  console.log(JSON.stringify(r,null,1));
  await b.close();
})();
