# N-queens problem

**Expected text.** `files/n-queens/queens.py`, a Python script, tries all the permutations of 8 columns in order, so the first valid one is
the first solution from left to right. It also counts the solutions for sizes 1 to 9 that way. The count for size 10 (724)
comes from OEIS A000170, which has the other counts too.

**Types.** `Board` has constructors (`made by`), so no code can make a board where two queens attack each other. The compiler
rejects `Board [...]` anywhere else with a clear message. This worked at the first try.

**Speed.** The counts up to 12 queens take 0.34 s natively, against 0.08 s for a simple program in C with one array
(`gcc -O2`). The program makes a new list for each board. The interpreter takes 2.8 s for the task.

## Difficulties

Missing:

- Nothing keeps the values of a list of optionals. The code needs
  `keep {_ match [$none {false}, $some {true}]}; map {_!}`, which says one idea in two steps and has an assertion that can
  never fail. The same line is in the solution of the knight's tour. A function such as `values of (List of T?)` would do.
- Nothing gives the first result of a block that gives an optional, which is what a search needs (`first of _ where` only
  takes a block that gives true or false). This solution calls itself on the rest of the list. The other two solutions
  define `first result for _ of _`, which could be in the module "algorithms".

Hard to read, but not wrong:

- Each command, also `search` and `run`, writes the note "This call was not computed at compile time because it needs more
  than 1000000 steps". For a program that is slow on purpose there is nothing to fix, and the note has no way to stop.
