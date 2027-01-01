# The film as one file: the 29th version's page untouched, with a small prelude before its script that answers the page's own requests
# for the sheet's rows and for her recorded clips from copies held inside the file. Nothing else of the page is changed.
import base64, json, os, re, hashlib, sys
SRC = '/home/claude/orbweb'
html = open(SRC + '/index.html', encoding='utf-8').read()
rows = open(SRC + '/now-boxes.json', encoding='utf-8').read()
json.loads(rows)                                            # it parses
clips = {}
for f in sorted(os.listdir(SRC + '/voice')):
    if f.endswith('.mp3'):
        clips[f[:-4]] = base64.b64encode(open(SRC + '/voice/' + f, 'rb').read()).decode('ascii')
prelude = r"""<script>
/* One-file copy: the sheet's rows and her recorded clips are held here, and the page's own requests for them are answered from these copies. */
(function(){
  var ROWS=%s, CLIPS=%s, made={};
  function clipUrl(id){ if(made[id])return made[id]; var b=CLIPS[id]; if(!b)return null; var s=atob(b),n=s.length,u=new Uint8Array(n); for(var i=0;i<n;i++)u[i]=s.charCodeAt(i);
    return made[id]=URL.createObjectURL(new Blob([u],{type:'audio/mpeg'})); }
  function clipOf(url){ var m=/(?:^|\/)voice\/([A-Za-z0-9_]+)\.mp3(?:[?#].*)?$/.exec(String(url)); return m&&CLIPS[m[1]]?m[1]:null; }
  var realFetch=window.fetch?window.fetch.bind(window):null;
  window.fetch=function(u,o){ var s=String(u&&u.url||u);
    if(/(?:^|\/)now-boxes\.json(?:[?#].*)?$/.test(s))return Promise.resolve(new Response(JSON.stringify(ROWS),{status:200,headers:{'Content-Type':'application/json'}}));
    var id=clipOf(s); if(id)return realFetch?realFetch(clipUrl(id)):Promise.reject(new Error('no fetch'));
    return realFetch?realFetch(u,o):Promise.reject(new Error('no fetch')); };
  var d=Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype,'src');
  Object.defineProperty(HTMLMediaElement.prototype,'src',{configurable:true,enumerable:d.enumerable,get:function(){return d.get.call(this)},
    set:function(v){ var id=clipOf(v); d.set.call(this,id?clipUrl(id):v); }});
})();
</script>
""" % (json.dumps(json.loads(rows), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'), json.dumps(clips, separators=(',', ':')))
# the prelude goes right before the page's own first script in the body
b = html.find('<body'); i = html.find('<script', b)
assert b > 0 and i > b
out = html[:i] + prelude + html[i:]
name = 'Aiming a self-interest universe - the film in one file.html'
open(name, 'w', encoding='utf-8').write(out)
print('clips inside:', len(clips), '| rows bytes:', len(rows), '| page as it was:', len(html), 'bytes, sha256', hashlib.sha256(html.encode()).hexdigest()[:16])
print('one file:', name, round(len(out.encode()) / 1e6, 2), 'MB')
# the page's own text is untouched: taking the prelude out again gives the page back, byte for byte
assert out.replace(prelude, '') == html
print('the page with the prelude taken out is the page as it was: yes')
