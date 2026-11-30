import sys; sys.setrecursionlimit(10000)
from functools import lru_cache
@lru_cache(None)
def u(n): return n if n <= 3 else (2*u(n//2) if n % 2 == 0 else 2*u(n//2) + u(n//2+1))
d = lambda n: 2*u(n) - u(n+1)
bad = [k for k in range(2, 200000) if d(2*k) != d(k) or d(2*k+1) != 4*u(k)]
print('failures 2<=k<200000:', len(bad), bad[:5])
print('k=0,1:', [(k, d(2*k), d(k), d(2*k+1), 4*u(k)) for k in (0, 1)])
