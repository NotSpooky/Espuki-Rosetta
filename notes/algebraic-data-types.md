# Algebraic data types

**Expected text.** A Python script that does the same insertion with the nested patterns of Python. It also walks each way
from the root to an empty tree and checks the colors, the count of black nodes and the order of the numbers.

## Missing

1. **No nested patterns, no pattern on two values and no arm for all other cases.** This task is the usual example for
   them. The four cases of the balance are one pattern with four alternatives in Python or ML. Here an arm only names a
   variant:

   ```text
   Sum [$red Nothing, $black Nothing] → Color.
   Sum [$empty Nothing, $node (Struct [$color Color, $left Tree])] → Tree.
   core {Tree $tree starts red} Boolean {tree match [$node [$color [$red], $left _] {true}, $empty {false}]}.
   ```

   The error is "`_` has no value here", with a suggestion to write `_ → received` first, which does not help. It could
   say that patterns have one level. The solution has a function that gives a red node as an optional, and a small
   `_ then {...}` that goes on when an optional has a value. The four cases stay visible, but they take 40 lines
   instead of 5, and the program computes all four each time.
2. **A parametrized type cannot hold itself**, so the tree only holds Integer values:

   ```text
   core {Tree of Type $itemType} Type {
     Sum [$empty Nothing, $node (Struct [$item itemType, $left (Tree of itemType), $right (Tree of itemType)])]
   }.
   core {start} (Tree of Integer) {(Tree of Integer) [$empty (nothing)]}.
   ```

   The error is "At most 100000 calls can run one inside another". It is loud, but it does not say that the type is the
   problem.

## Small things

- `espuki format` changes `10_006` to `10006`, and leaves some lines of more than 130 characters while it splits shorter
  ones.
- The 30,000 insertions take 0.03 s in the native program and 5.6 s in the interpreter.
- The recursive types, the generic `_ then {...}` and the list of optionals worked at the first try.
