import os,sys
sys.set_int_max_str_digits(0); sys.setrecursionlimit(100000)
E=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../expected/")
def primes(n): return [k for k in range(2,n+1) if all(k%d for d in range(2,int(k**.5)+1))]
# Below 1000000: trial division by the primes up to 1000, another method than the sieve.
small=primes(1000)
def is_prime(k):
  for p in small:
    if p*p>k: return True
    if k%p==0: return False
  return True
count=sum(is_prime(k) for k in range(2,1000001))
open(E+"sieve-of-eratosthenes.txt","w").write(f"Primes up to 100: {' '.join(map(str,primes(100)))}\nPrimes up to 1000000: {count}\n")
s=str(5**(4**(3**2)))
assert s.startswith("62060698786608744707") and s.endswith("92256259918212890625")
open(E+"arbitrary-precision-integers.txt","w").write(f"{s[:20]}...{s[-20:]}\nDigits: {len(s)}\n")
def a(m,n): return n+1 if m==0 else a(m-1,1) if n==0 else a(m-1,a(m,n-1))
t=[f"A({m}, 0 to 6): "+" ".join(str(a(m,n)) for n in range(7)) for m in range(4)]
s=str(2**65536-3)
t+=[f"A(4, 1): {2**16-3}",f"A(4, 2): {s[:20]}...{s[-20:]} with {len(s)} digits"]
open(E+"ackermann-function.txt","w").write("\n".join(t)+"\n")
