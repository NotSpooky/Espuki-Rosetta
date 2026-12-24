# Arbitrary-precision integers (included)

**Expected text.** `files/arbitrary-precision-integers/expected.py` computes `5**(4**(3**2))` in Python and asserts the first and last
twenty digits that the task gives. The number has 183,231 digits.

The task itself was easy: `LargeInteger` needs no configuration, and the native program takes about 0.1 s.

## Missing: a power of integers
There is no `_ to the power _` for `LargeInteger`, `Integer` or `NaturalNumber`. The module "math" has it for `Float64` only.
The solution defines it by repeated squaring, in ten lines.

## Speed of very large integers
`../findings/large-integer-text.espuki` computes 5^n and does one more operation. The times leave out the power, except in its own
column. Python's times are from the same computer, which also ran other work, so all of them are approximate.

| Digits | Power | To text | To text and back | Divided by 3^n | Python: power, text, division |
|---|---|---|---|---|---|
| 183,231 | 0.01 s | 0.07 s | 0.09 s | 0.05 s | not measured |
| 1,000,001 | 0.12 s | 0.9 s | 1.2 s | 1.5 s | 0.4 s, 1.0 s, 0.4 s |
| 2,795,881 | 0.6 s | 5.4 s | 6.8 s | 11 s | 1.6 s, 1.3 s, 1.2 s |

- The power is faster than Python's. 5^14306770, with ten million digits, took 4.3 s and 14 MB.
- Text and division grow with about the square of the digits: 2.8 times the digits take 6 and 7 times as long. The text and
  the division of the number with ten million digits did not end in 12 s. PROJECT_STRUCTURE.md says this for division. For
  text it only gives "a million digits take about a second", which is right.
- The time for "Divided by 3^n" includes computing 3^n.
- I found no wrong result: the text of each number, read again, gave the same number.

## Hard to find
- `espuki search <program> power` says "Nothing matches `power`", although the module "math" has `_ to the power _`. The search
  does not see the modules that the program does not import, and does not say so.
- `kind:intrinsic layer:core` finds nothing, because the pure operations of the language have the layer "functional".
