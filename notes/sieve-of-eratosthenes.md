# Sieve of Eratosthenes

**Expected text.** `files/sieve-of-eratosthenes/expected.py` finds the primes by trial division in Python, which is another method.
The known count of the primes up to 1,000,000 is 78,498.

## Speed

The solution keeps a list with a Boolean for each number, and changes its items in place. Native times:

| Limit | C, array of bytes | The solution |
|---|---|---|
| 1,000,000 | under 0.01 s | 0.01 s, 13 MB |
| 10,000,000 | 0.01 s, 10 MB | 0.09 s, 125 MB |

The interpreter takes about 3 s for the program of the task, which finds the primes up to 1,000,000 twice.

A list can have another item at an index (`_ with _ as _`) since the commit dd00b39. Before that, the solution kept the
candidates as the keys of a map, and 10,000,000 took 9.4 s and 1.2 GB.

Nothing else was hard with the current compiler.
