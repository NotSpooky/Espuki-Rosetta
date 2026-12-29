# Problems found in Espuki

We found these problems while we solved the tasks. You can reproduce them with the programs in this folder, and the
details are in the notes of each task. Unless the table gives another commit, we measured the times with native programs
built with the compiler at commit `6a311d2`, on a computer that was also doing other work. The programs use the function
names of commit `a3467a0`.

## Slow

| Problem | Example | Measured |
|---|---|---|
| Text of very large integers grows almost with the square of the digits. | `large-integer-text` | With commit `60fcf05`: 1 million digits in 0.5 s, and 2.8 million in 2.9 s. Python needs 0.35 s and 1.0 s. |

## Missing

| Need | Example |
|---|---|
| Nested patterns, and an arm for all other cases in `match` | `nested-pattern` |
| A list of struct literals as a list of a struct type with a name | `pairs-as-structs` |
| A list literal as a value of a list type with a name, in `followed by` | `named-list` |
| A bounded integer as a position in `at`, when its range fits | `bounded-index` |
| `map` with a block over constants in shell code | `shell-map-of-constants` |
| Proofs about what a fold keeps true at each step, such as the length of a list that a sort changes | `../notes/files/heapsort/prove-heap` |

The standard library also has no function for the first entry of a map and no priority queue, so we wrote both in the
solutions for the priority queue and for Huffman coding.
