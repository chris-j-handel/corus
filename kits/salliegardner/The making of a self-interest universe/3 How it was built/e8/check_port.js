// the page's three functions, held against what Exhibit ONE's own code gave for the same societies
const fs=require('fs');const src=fs.readFileSync(process.argv[2],'utf8');
const m=src.match(/function _1_now_existing[\s\S]*?return _16_next\}/);if(!m){console.log('FAIL the three functions were not found in',process.argv[2]);process.exit(1)}
const F=new Function(m[0]+';return{_1_now_existing,_9_next_co_discovering,_17_next_existing}')();
const cases=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));let bad=0,mom=0;
const J=x=>JSON.stringify(x);
cases.forEach((c,ci)=>{let soc=new Map(Object.entries(c.start).map(([s,[p,r]])=>[s,[p,r]]));const coup=new Map(c.coup.map(([s,n,to])=>[s+'|'+n,to]));
  c.out.forEach((o,mi)=>{for(const[s,k,v]of(c.extra[mi]||[])){const e=soc.get(s);soc.set(s,[e[0],e[1].concat([[k,v]])])}
    for(const[s,[p,r]]of soc){const got=F._1_now_existing(p,r);if(J(got)!==J(o.one[s])){if(bad<3)console.log('differs: society',ci,'moment',mi,'self',s,J(got),J(o.one[s]));bad++}}
    soc=F._17_next_existing(soc,coup);const got=Object.fromEntries([...soc].map(([s,v])=>[s,v]));
    if(J(got)!==J(o.soc)){if(bad<3)console.log('differs: society',ci,'moment',mi,J(got).slice(0,200),J(o.soc).slice(0,200));bad++}mom++})});
console.log(bad?'FAIL':'ok',cases.length,'societies,',mom,'moments:',bad,'differ');process.exit(bad?1:0);
