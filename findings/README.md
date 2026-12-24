# Problems found in Espuki

These problems came up while solving the tasks. The programs in this folder repeat them, and the notes of each task have
the details. Times are from native programs built with the compiler at commit `6a311d2`, on a computer that was also doing
other work. The programs here use the names of the commit `a3467a0`. "Notes" marks a measurement or a result that comes
from the notes of a task and was not repeated afterwards.

## Slow

| Problem | Example | Measured |
|---|---|---|
| Looking up a list in a map through a function, and then adding to it, copies the list. `espuki copies` reports no copy. | `lookup-through-function-copies` | 100,000 items: 1.6 s |
| A fold that carries an optional struct copies the lists of the struct. `espuki copies` reports no copy. | `fold-with-optional-copies` | 40,000 items: 0.4 s; 80,000: 1.5 s |
| Adding to a list while a text or list read from it is in use copies the list. `espuki copies` reports this one. | `read-then-add-copies` | 40,000 steps: 1.1 s; 80,000: 5.1 s |
| `_ without first 1` takes time in proportion to the list. | `take-from-front` | 100,000 items: 0.33 s; 200,000: 1.4 s |
| `joined with` in a loop copies the text. | `add-to-text` | 200,000 turns: 2.8 s; 400,000: 10.8 s |
| Shell code has no loop over a list, and a function that calls itself is slow. | `shell-loop-over-list` | 320,000 items: 3.7 s |
| A struct of two numbers in a tail call is slower than the two numbers apart. | `loop-with-struct`, `loop-with-numbers` | 1.48 s and 0.70 s |
| Text and division of very large integers grow with the square of the digits. | `large-integer-text` | Notes: 2.8 million digits to text in 5.4 s |

## Missing

| Need | Example |
|---|---|
| Change the item at a position of a list | `list-replace` |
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
