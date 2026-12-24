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

## Defects

| Problem | Example |
|---|---|
| Cancelling `all of _` or `race of _` that nothing awaits stops the program, against the documentation. | `cancel-joined-promise` |
| `map async` over a list of exclusive values is refused, although each block gets another item. | `exclusive-list` |
| `(J?) of j` fails for a struct type with a name. | `named-optional` |
| `U8String of [letter]` fails for a Char, and the error names a type that code cannot write. | `char-list` |
| Compile-time evaluation computes a constant table again for each item, and so passes the limit of steps. | `table-at-compile-time` |
| `espuki prove` gives no answer and prints nothing for one property (notes: stopped after 55 s). | `prove-does-not-end` |
| `espuki format` puts a text of several lines on one line. | `longtext` |
| The language guide lists `Set of T`, which does not exist. | `set` |

## Errors that hide the cause

| Problem | Example |
|---|---|
| In shell code, passing the limit of compile-time steps gives "Shell code cannot transform data". | `shell-step-limit` |
| A calculated list of pairs does not become a map, and the error shows two types that look the same. | `pairs-map` |
| A type function that shares a word with a parameter gives an error in the caller. | `clash` |
| A type that contains itself gives the error of the limit of nested calls. | `recursive-parametrized-type` |
| A nested pattern gives an error about `_`. | `nested-pattern` |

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
- the next step of a calculation only when the one before succeeded (arithmetic evaluation, algebraic data types)
- whether a map has a key, and a lookup with a default value (Dijkstra's algorithm, topological sort)
- the first entry of a map, and a priority queue (priority queue, Huffman coding)
- powers of integers (arbitrary-precision integers)
- finding and replacing a text inside another one (Markov algorithm)
- a fold that can stop early (LZW)
