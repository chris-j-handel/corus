#!/usr/bin/env python3
# rebuild_all.py  --  Reading N on the All-Parity Surface
# Regenerates every kept sheet and prints every verdict from N alone.
# Natural Intelligence Living Expedition, v416 session.  Run:  python3 rebuild_all.py
import math

N = 27196050686631610971790772082972747913493289316883675977600339321790191242742247769300182057755322323369197655812410541007837671273885811692949400654391371689863538279485256685527718384045137365255238085332897730786392952344744029359903832302445974962538336720315843343486969641267241389510314781159937704744509713732445538539978581607553866270413197277828132487435507982935436939519769090996169989175318080786371276131837356016221364502886250372736969312229180392115166469417848110483747473095990271675387594596070826130421973006995660785403153911072556310458655027307716287082514900764401267148617552189443398827551

NROWS, NCOLS = 32, 64
b = bin(N)[2:].zfill(NROWS*NCOLS)
assert len(b) == 2048

def bit(r,c):  return int(b[r*NCOLS + c])              # sheet1: raw binary surface
def tab2(r,c): return bit(r,c) + (1 if c % 2 == 0 else 0)   # sheet2: all-parity net (0/1/2)
def me(r,c,ar,ac): return ((r-ar)+(c-ac)) % 2          # me-parity: 0 at apex

def write_sheet(fname, title, valfunc):
    L=[title, ""]
    L.append("row |"+"".join(f"{'b'+str(bk):^4}|" for bk in range(16)))
    L.append("    |"+"".join(f"{str(bk*4)+'-'+str(bk*4+3):^4}|" for bk in range(16)))
    L.append("----+"+("----+")*16)
    for r in range(NROWS):
        row=f"{r:>3} |"
        for bk in range(16):
            s="".join((lambda v: str(v) if v is not None else ".")(valfunc(r,c)) for c in range(bk*4,bk*4+4))
            row+=s+"|"
        L.append(row)
    open(fname,"w").write("\n".join(L)+"\n")
    return fname

# ---- sheet1: binary surface ----
write_sheet("sheet1_binary.txt", "SHEET 1  binary surface of N  (64 cols x 32 rows, counting-from-0)",
            lambda r,c: bit(r,c))

# ---- sheet2: all-parity surface ----
write_sheet("sheet2_all_parity.txt", "SHEET 2  all-parity net of N  (value = bit + 1 at even cols; 0/1/2)",
            lambda r,c: tab2(r,c))

# ---- cone by ray targets (original cone) ----
def cone_rays(ar,ac,tA,tB):
    d1=(tA[0]-ar, tA[1]-ac); d2=(tB[0]-ar, tB[1]-ac)
    def val(r,c):
        if c < ac: return None
        s1 = d1[1]*(r-ar) - d1[0]*(c-ac)
        s2 = d2[1]*(r-ar) - d2[0]*(c-ac)
        inside = (s1>=0 and s2<=0) or (s1<=0 and s2>=0)
        return tab2(r,c)+me(r,c,ar,ac) if inside else None
    return val
v = cone_rays(10,30,(3,51),(12,58))
write_sheet("cone_apex_10_30.txt", "CONE  apex (10,30), rays through (3,51) and (12,58), me-parity net (0/1/2/3)",
            lambda r,c: v(r,c) if r<=10 else None)

# ---- cone by diagonal axis (the two address cones) ----
def cone_diag(ar,ac,axis,half_deg):
    def val(r,c):
        dr,dc=r-ar,c-ac
        if dr==0 and dc==0: return tab2(r,c)+me(r,c,ar,ac)
        vx,vy=dc,-dr; ax,ay=axis[1],-axis[0]
        cosang=(vx*ax+vy*ay)/(math.hypot(vx,vy)*math.hypot(ax,ay))
        ang=math.degrees(math.acos(max(-1,min(1,cosang))))
        return tab2(r,c)+me(r,c,ar,ac) if ang<=half_deg else None
    return val
write_sheet("tab8_cone_at_2001_split.txt","TAB 8  cone at the 2001 split-point address (31,17), axis up-right, half-angle 22 deg",
            cone_diag(31,17,(-1,1),22))
write_sheet("tab9_cone_at_47_tail.txt","TAB 9  cone at the 47 address (0,47), axis down-right, half-angle 22 deg",
            cone_diag(0,47,(1,1),22))

# ---- verdicts ----
print("N:", N.bit_length(), "bits,", len(str(N)), "digits")
rem=N; small=[]
for p in range(2,1000):
    if all(p%k for k in range(2,int(p**0.5)+1)):
        while rem%p==0: small.append(p); rem//=p
print("small prime divisors of N:", small, " -> N = 43 x 241 x C")
print("cofactor C:", rem.bit_length(), "bits,", len(str(rem)), "digits")
def mr(n,k=20):
    import random
    if n<2: return False
    for sp in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%sp==0: return n==sp
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for _ in range(k):
        a=random.randrange(2,n-1);x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=pow(x,2,n)
            if x==n-1: break
        else: return False
    return True
print("C prime?", mr(rem), " (composite => more factors hidden)")
print()
print("prime-seat verdicts (leftover 0 = divides N):")
for p in [43,241,3,11,23,29,47,431]:
    print(f"  {p:>4}  N%{p} = {N%p:>4}   {'same-existing' if N%p==0 else 'other-than'}")
print()
print("47 appears:", "gap 2048-2001 =",2048-2001,"| 188 = 2^2 *",188//4," (but N%47 =",N%47,"-> 47 misses N)")
left ="".join(ch if (i%64)<32 else "0" for i,ch in enumerate(b))
Mleft=int(left,2); Mright=N-Mleft
r2=Mright; mf=[]
for p in [3,11,431]:
    while r2%p==0: mf.append(p); r2//=p
print("Mright = N - Mleft:", Mright.bit_length(),"bits =", mf,"x (",r2.bit_length(),"bit composite )")
print("widths: N 2048 = 2^11 ;  cofactor 2001 = 3*23*29 ;  gap 47 = 6*8-1")
print("triangulation: cones at (31,17) and (0,47) both reach (6,51)")
print()
print("sheets written: sheet1_binary.txt, sheet2_all_parity.txt, cone_apex_10_30.txt, tab8_cone_at_2001_split.txt, tab9_cone_at_47_tail.txt")
