# Ackermann function

**Expected text.** `files/ackermann-function/expected.py` computes the table in Python with the definition, and A(4, 1) and A(4, 2)
with the known formula A(4, n) = 2^(2^...) - 3, which gives 2^16 - 3 and 2^65536 - 3. The program also asserts that its two
functions agree on the table.

The definition was easy to write, and nothing in the language made it awkward.

## Limit: 100,000 calls inside another
A(3, n) needs about 2^(n + 3) calls inside another. A(3, 13) = 65,533 works and A(3, 14) = 131,069 stops, as documented:

    An assertion failed: At most 100000 calls can run one inside another, and this call would go past that.

- The report names the call, its values and the callers, and says how many tail calls it left out. It is clear.
- `files/ackermann-function/depth.espuki` repeats it in one line of recursion. 99,997 calls work and 100,000 do not, in the native
  program and in the interpreter alike.
- The limit is a constant of the compiler (`CALL_DEPTH_LIMIT`), and I found no option of `espuki` that raises it for one program.
- The solution adds `large ackermann of _ and _`, which applies A(m - 1, _) in a loop and uses closed forms for the first
  rows. It gives A(4, 2), with 19,729 digits, and the whole program takes 0.24 s.

## Speed
`files/ackermann-function/ack.espuki` has the definition with both types of number. Native times:

| Call | `NaturalNumber` | `LargeInteger` |
|---|---|---|
| A(3, 10) | 0.08 s | 0.38 s |
| A(3, 13) | 6.1 s | 27.7 s |

A(3, 13) makes about 2.9 thousand million calls, so a call with `NaturalNumber` takes about 2 ns. `LargeInteger` takes 4 to 5
times as long although every number here fits in 64 bits. The documents say that each `LargeInteger` is a block of memory
with a reference count, which may explain it; I did not profile it. The interpreter takes 1.6 s for A(3, 8), and did not
finish A(3, 14) in 50 s.
