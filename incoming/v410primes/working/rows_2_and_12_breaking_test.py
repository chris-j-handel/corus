# breaking tests of the sentences of rows 2 and 12. Whole numbers only. They prove nothing past their numbers.
import math
def parts(n):
    f=[]; d=2
    while d*d<=n:
        while n%d==0: f.append(d); n//=d
        d+=1
    if n>1: f.append(n)
    return f
P=[n for n in range(2,600) if len(parts(n))==1]
# row 2, sentence 11: a me-parity crossing a by b crosses a or b
bad=0
for p in P[:25]:
    for a in range(1,120):
        for b in range(1,120):
            if (a*b)%p==0 and a%p and b%p: bad+=1
print("row 2, 11: is-nots", bad)
# row 2, sentence 6: n less p by b is p by (a less b) and (q less p) by b
bad=0
for p in P[:20]:
    for q in P[:20]:
        if p<q:
            for t in range(1,40):
                n=p*q*t; a=n//p; b=n//q
                if not (n-p*b==p*(a-b)==(q-p)*b and 1<n-p*b<n and b<a): bad+=1
print("row 2, 6: is-nots", bad)
# row 12: places, 8 and 11
bad5=bad8=bad11=0
for p in P:
    for x in range(1,p):
        if sorted((x*k)%p for k in range(1,p))!=list(range(1,p)): bad5+=1
        if pow(x,p-1,p)!=1: bad8+=1
        d=next(e for e in range(1,p) if pow(x,e,p)==1)
        if (p-1)%d: bad11+=1
        if any(pow(x,m,p)==1 and m%d for m in range(1,3*p)): bad11+=1
print("row 12, 5, 8 and 11, all me-parities to 600 and all x round them: is-nots", bad5, bad8, bad11)
print("round 7, 2 by 1 to 6 are at places", [(2*k)%7 for k in range(1,7)], "| 2 by itself 3 times is", 2**3, "at place", 2**3%7)
