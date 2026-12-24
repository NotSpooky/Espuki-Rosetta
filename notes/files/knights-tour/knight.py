# Independent check: legality of a printed board, and the same search (fewest ways out, ties by file then rank).
import sys
def nbrs(s): return [(f,r) for f in range(1,9) for r in range(1,9) if sorted((abs(f-s[0]),abs(r-s[1])))==[1,2]]
backs=0
def solve(path):
    global backs
    if len(path)==64: return path
    free=lambda s,seen:[n for n in nbrs(s) if n not in seen]
    for n in sorted(free(path[-1],path),key=lambda n:len(free(n,path+[n]))):
        t=solve(path+[n])
        if t: return t
    backs+=1
def show(t):
    pos={s:i+1 for i,s in enumerate(t)}
    return "\n".join([" ".join([str(r)]+["%2d"%pos[f,r] for f in range(1,9)]) for r in range(8,0,-1)]+["   "+"  ".join("abcdefgh")])
def verify(text,start):
    rows=[l.split() for l in text.strip().split("\n")]
    pos={int(rows[i][f]):(f,int(rows[i][0])) for i in range(8) for f in range(1,9)}
    assert sorted(pos)==list(range(1,65)) and pos[1]==start
    assert all(sorted((abs(pos[i][0]-pos[i+1][0]),abs(pos[i][1]-pos[i+1][1])))==[1,2] for i in range(1,64))
for f in range(1,9):
    for r in range(1,9):
        name="abcdefgh"[f-1]+str(r); text=open(f"t_{name}.txt").read()
        verify(text,(f,r)); 
        if name=="d4": assert (f,r)==(4,4)
        same=show(solve([(f,r)]))==text.rstrip("\n")
        if not same or backs: print(name,"same" if same else "different",backs,"dead ends")
        backs=0
print("all legal")
open("knights-tour-a1.txt","w").write(show(solve([(1,1)]))+"\n")
open("knights-tour-d4.txt","w").write(show(solve([(4,4)]))+"\n")
