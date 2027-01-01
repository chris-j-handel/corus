import sys
from PIL import Image
name,n,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
sz=int(sys.argv[4]) if len(sys.argv)>4 else 320
ims=[Image.open(f"/home/claude/orbweb_test/s_{name}_{i}.jpg").resize((sz,sz)) for i in range(n)]
rows=(n+cols-1)//cols
W=Image.new("RGB",(sz*cols,sz*rows))
for i,im in enumerate(ims): W.paste(im,((i%cols)*sz,(i//cols)*sz))
W.save(f"/home/claude/orbweb_test/tile_{name}.jpg",quality=85)
