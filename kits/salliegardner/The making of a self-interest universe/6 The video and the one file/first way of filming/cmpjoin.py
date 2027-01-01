import mmap
segs=[('1_bridge',0,398),('2_hub',398,1434),('3_radii',1434,3512),('4_aux',3512,4509),('5_sticky',4509,6999),('6_finish',6999,7337),('7_work',7337,9560)]
def frames(name,want,k0):
    f=open('/home/claude/film_render/seg/%s.mjpeg'%name,'rb'); m=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ); idx=[]; i=0
    while True:
        i=m.find(b'\xff\xd8\xff',i)
        if i<0: break
        idx.append(i); i+=3
    idx.append(len(m)); out={j:bytes(m[idx[j-k0]:idx[j-k0+1]]) for j in want}; m.close(); f.close(); return out
R='/home/claude/film_render/rejoin/'
for si in range(1,7):
    name,k0,k1=segs[si]; pname,pk0,pk1=segs[si-1]
    prev=frames(pname,[k0-1],pk0)[k0-1]; own=frames(name,list(range(k0,k0+30)),k0)
    a=[open(R+'a%d.jpg'%k,'rb').read() for k in range(k0,k0+30)]; b=[open(R+'b%d.jpg'%k,'rb').read() for k in range(k0,k0+30)]; bprev=open(R+'b%d.jpg'%(k0-1),'rb').read()
    same_ab=sum(x==y for x,y in zip(a,b)); diff_own=[k0+i for i in range(30) if own[k0+i]!=b[i]]
    d=(str(diff_own[0])+'..'+str(diff_own[-1])+' ('+str(len(diff_own))+')') if diff_own else 'none'
    print('join %4d | frame before it equals the stage file own last frame: %s | started-here equals unbroken: %d of 30 | stored frames that differ from unbroken: %s'%(k0,bprev==prev,same_ab,d))
