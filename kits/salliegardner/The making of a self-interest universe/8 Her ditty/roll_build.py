import base64
F='/home/claude/film_render/node_modules/@fontsource/spectral/files/spectral-latin-'
b=lambda n:base64.b64encode(open(F+n+'.woff2','rb').read()).decode()
h=open('roll_page.html').read().replace('@@R@@',b('400-normal')).replace('@@B@@',b('600-normal')).replace('@@JS@@',open('her_ditty.js').read())
open('Her ditty on a player piano.html','w').write(h)
