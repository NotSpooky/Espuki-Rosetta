# Sieve of Eratosthenes

**Expected text.** `files/sieve-of-eratosthenes/expected.py` finds the primes by trial division in Python, which is another method.
The known count of the primes up to 1,000,000 is 78,498.

## Missing: a list cannot replace one of its items
I wanted a list of flags and `flags with index as (false)` for each multiple. `files/sieve-of-eratosthenes/no-item-change.espuki`:

    core {crossed (List of Boolean) $flags at NaturalNumber $index} (List of Boolean) {flags with index as (false)}.
    error: No function matches `(List of Boolean) with NaturalNumber as Boolean`.

`_ with _ as _` exists for maps only. The solution keeps the candidates as the keys of a map and removes the multiples with
`_ without _`. That is a true sieve, but each removal searches a tree, and each number takes about 120 bytes.

| Limit | C, array of bytes | Map (the solution) | All multiples in a list, sorted | New list of flags for each prime |
|---|---|---|---|---|
| 1,000,000 | under 0.01 s | 0.55 s, 122 MB | 0.11 s, 77 MB | 0.20 s, 10 MB |
| 4,000,000 | not measured | 3.3 s, 489 MB | 0.48 s, 310 MB | 1.4 s |
| 10,000,000 | 0.01 s, 10 MB | 9.4 s, 1.2 GB | 1.3 s, 0.8 GB | 5.3 s, 52 MB |

The programs are `sievec`, `sieve_set`, `sieve_sort` and `sieve_rebuild` in `files/sieve-of-eratosthenes`. The computer also ran
other work, so the times are approximate. The sorted version is faster, but it hides the crossing out. The last version
divides every number by every prime, so it is not the algorithm of the task. In the interpreter the solution takes 6 s.

## Defect in the documents: `Set of T` does not exist
`espuki guide` (`LanguageGuide.md`, line 22) lists `Set of T` as a basic type. `files/sieve-of-eratosthenes/set-type.espuki` gives
`error: There is no type named Set.` I used `Map [$key NaturalNumber, $value Nothing]`.

## Defect in an error: a list of pairs does not become a map
`files/sieve-of-eratosthenes/entries-to-map.espuki`:

    Flags of (numbers map {[$key _, $value (true)]})
    error: There is no conversion from List of [$key NaturalNumber, $value Boolean] to Flags.

The same code works with `(Struct [$key NaturalNumber, $value Boolean])` before the pairs. The error shows a type that reads
exactly like the one that converts, so it does not help. A test program, `tests/programs/maps.espuki`, had the answer.
