import base64,json
F='/home/claude/film_render/node_modules/@fontsource/spectral/files/spectral-latin-'
b=lambda n:base64.b64encode(open(F+n+'.woff2','rb').read()).decode()
data=open('/tmp/orch/mini.json').read()
html=open('page.html',encoding='utf-8').read().replace('@@R@@',b('400-normal')).replace('@@B@@',b('600-normal')).replace('@@I@@',b('400-italic')).replace('@@DATA@@',data)
open('index.html','w',encoding='utf-8').write(html); print(len(html))
