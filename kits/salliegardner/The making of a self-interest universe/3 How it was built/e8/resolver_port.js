/* ---- Exhibit ONE · Natural Resolver. Its three functions, rewritten line for line from the exhibit's own code into this page's language, each name kept.
   A parity is 1, -1 or 0. A list is pairs in order; a same-existing-society and its bi-couplings are Maps, as the exhibit's are dicts.
   One thing is written another way: a bi-coupling's pair, a self with 6, 10 or 9, is one string, the self and the name with a bar between.
   It is held against the exhibit's own code under Sources. ---- */
function _1_now_existing(_3_now_co_observing,_2_now_possibling){
  const _14_next_possibling=new Map();
  for(const[_4_now_co_same_existing,_7_now_observing]of _2_now_possibling){
    if(_7_now_observing!==0){
      const _15_next_observing=_14_next_possibling.get(_4_now_co_same_existing);
      if(_15_next_observing===undefined)_14_next_possibling.set(_4_now_co_same_existing,_7_now_observing>0?1:-1);
      else if((_15_next_observing>0)!==(_7_now_observing>0))_14_next_possibling.set(_4_now_co_same_existing,0)}}
  const _12_next_co_same_existing=new Map(_14_next_possibling);
  for(const[_4_now_co_same_existing,_7_now_observing]of _3_now_co_observing){
    const _15_next_observing=_14_next_possibling.has(_4_now_co_same_existing)?_14_next_possibling.get(_4_now_co_same_existing):0;
    if(_15_next_observing!==0&&(_15_next_observing>0)===(_7_now_observing>0))_12_next_co_same_existing.set(_4_now_co_same_existing,0);
    else _12_next_co_same_existing.set(_4_now_co_same_existing,_7_now_observing>0?-1:1)}
  const _10_next_co_possibling=[..._12_next_co_same_existing];
  const _11_next_co_observing=new Map(_3_now_co_observing);
  for(const[_4_now_co_same_existing,_7_now_observing]of _10_next_co_possibling)
    if(_7_now_observing!==0)_11_next_co_observing.set(_4_now_co_same_existing,_7_now_observing);
  return[_10_next_co_possibling,[..._11_next_co_observing]]}
function _9_next_co_discovering(_10_next_co_possibling,_5_now_co_existing){
  return _10_next_co_possibling.map(([_13_next_discovering,_15_next_observing])=>[_5_now_co_existing.get(_13_next_discovering),_15_next_observing])}
function _17_next_existing(_16_next_same_existing,_5_now_co_existing){
  const _8_now_same_existing=new Map(),_14_next_possibling=new Map();
  for(const _13_next_discovering of _16_next_same_existing.keys())_14_next_possibling.set(_13_next_discovering,[]);
  for(const[_13_next_discovering,[_3_now_co_observing,_2_now_possibling]]of _16_next_same_existing){
    const[_10_next_co_possibling,_11_next_co_observing]=_1_now_existing(_3_now_co_observing,_2_now_possibling);
    _8_now_same_existing.set(_13_next_discovering,_11_next_co_observing);
    const _6_now_co_possibling=_10_next_co_possibling;
    for(const[_4_now_co_same_existing,_15_next_observing]of _9_next_co_discovering(
        [[_13_next_discovering+'|6',_6_now_co_possibling],[_13_next_discovering+'|10',_10_next_co_possibling],[_13_next_discovering+'|9',_10_next_co_possibling]]
          .filter(([_4_now_co_same_existing])=>_5_now_co_existing.has(_4_now_co_same_existing)),_5_now_co_existing))
      _14_next_possibling.get(_4_now_co_same_existing).push(..._15_next_observing)}
  const _16_next=new Map();
  for(const _13_next_discovering of _16_next_same_existing.keys())
    _16_next.set(_13_next_discovering,[_8_now_same_existing.get(_13_next_discovering),_14_next_possibling.get(_13_next_discovering)]);
  return _16_next}
