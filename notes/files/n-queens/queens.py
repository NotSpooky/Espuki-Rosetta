from itertools import permutations
ok=lambda p:len({c+r for r,c in enumerate(p)})==len({c-r for r,c in enumerate(p)})==len(p)
A=[1,0,0,2,10,4,40,92,352,724] # OEIS A000170, n = 1 to 10
for n in range(1,10): assert sum(map(ok,permutations(range(n))))==A[n-1]
first=next(p for p in permutations(range(8)) if ok(p))  # permutations come in lexicographic order
for c in first: print(" ".join("Q" if x==c else "." for x in range(8)))
print("\nSolutions for each size:")
for n,a in enumerate(A,1): print(f"{n}: {a}")
