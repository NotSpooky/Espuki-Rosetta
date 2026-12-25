# Problems found in Espuki

These problems came up while solving the tasks. The programs in this folder repeat them, and the notes of each task have
the details. Times are from native programs built with the compiler at commit `6a311d2`, on a computer that was also doing
other work. The programs here use the names of the commit `a3467a0`. "Notes" marks a measurement or a result that comes
from the notes of a task and was not repeated afterwards.

## Slow

| Problem | Example | Measured |
|---|---|---|
| Text of very large integers grows almost with the square of the digits. | `large-integer-text` | With commit `60fcf05`: 1 million digits in 0.5 s, and 2.8 million in 2.9 s. Python needs 0.35 s and 1.0 s. |

## Missing

| Need | Example |
|---|---|
| Structs as keys of a map | `struct-key` |
| Generic types that contain themselves, such as a tree of any type | `recursive-parametrized-type` |
| Nested patterns, and an arm for all other cases in `match` | `nested-pattern` |
| A list of struct literals as a list of a struct type with a name | `pairs-as-structs` |
| A list literal as a value of a list type with a name, in `followed by` | `named-list` |
| A bounded integer as a position in `at`, when its range fits | `bounded-index` |
| `map` with a block over constants in shell code | `shell-map-of-constants` |
| Proofs that see that a rising position ends a recursion, and proofs that a sort gives an ordered list | `prove-rising-position` |

These functions are also missing, and several solutions had to write them:

- the first result of a block that gives an optional (knight's tour, Sudoku)
- the values that exist in a list of optionals (N-queens, knight's tour)
- whether a map has a key, and a lookup with a default value (Dijkstra's algorithm, topological sort)
- the first entry of a map, and a priority queue (priority queue, Huffman coding)
- powers of integers (arbitrary-precision integers)
- finding and replacing a text inside another one (Markov algorithm)
- a fold that can stop early (LZW)
