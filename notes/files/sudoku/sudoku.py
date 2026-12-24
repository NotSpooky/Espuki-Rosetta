# Exact cover by plain backtracking over cells in order with bit masks; counts all solutions.
P="8........ ..36..... .7..9.2.. .5...7... ....457.. ...1...3. ..1....68 ..85...1. .9....4..".split()
def pic(g):
    out=[]
    for r in range(9):
        if r in(3,6): out.append("------+-------+------")
        out.append(" | ".join(" ".join(str(x) if x else "." for x in g[r][c:c+3]) for c in (0,3,6)))
    return out
g=[[0 if ch=="." else int(ch) for ch in row] for row in P]
start=pic(g); sols=[]
R=[0]*9;C=[0]*9;B=[0]*9
for r in range(9):
    for c in range(9):
        if g[r][c]: b=1<<g[r][c]; R[r]|=b;C[c]|=b;B[r//3*3+c//3]|=b
E=[(r,c) for r in range(9) for c in range(9) if not g[r][c]]
def go():
    best=None
    for r,c in E:
        if not g[r][c]:
            m=R[r]|C[c]|B[r//3*3+c//3]; n=9-bin(m).count("1")
            if best is None or n<best[0]: best=(n,r,c,m)
    if best is None: sols.append([x[:] for x in g]); return
    _,r,c,m=best; q=r//3*3+c//3
    for d in range(1,10):
        b=1<<d
        if not m&b:
            g[r][c]=d;R[r]|=b;C[c]|=b;B[q]|=b; go(); g[r][c]=0;R[r]^=b;C[c]^=b;B[q]^=b
go()
assert len(sols)==1
s=sols[0]; full=set(range(1,10))
assert all(set(x)==full for x in s) and all({s[r][c] for r in range(9)}==full for c in range(9))
assert all({s[a+i][b+j] for i in range(3) for j in range(3)}==full for a in(0,3,6) for b in(0,3,6))
assert all(P[r][c] in(".",str(s[r][c])) for r in range(9) for c in range(9))
print("\n".join(start+[""]+pic(s)))
