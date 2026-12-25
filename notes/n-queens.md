# N-queens problem

**Expected text.** `files/n-queens/queens.py`, a Python script, tries all the permutations of 8 columns in order, so the first valid one is
the first solution from left to right. It also counts the solutions for sizes 1 to 9 that way. The count for size 10 (724)
comes from OEIS A000170, which has the other counts too.

**Types.** `Board` has constructors (`made by`), so no code can make a board where two queens attack each other. The compiler
rejects `Board [...]` anywhere else with a clear message. This worked at the first try.

**Speed.** The counts up to 12 queens take 0.34 s natively, against 0.08 s for a simple program in C with one array
(`gcc -O2`). The program makes a new list for each board. The interpreter takes 2.8 s for the task.

## Difficulties

Hard to read, but not wrong:

- Each command, also `search` and `run`, writes the note "This call was not computed at compile time because it needs more
  than 1000000 steps". For a program that is slow on purpose there is nothing to fix, and the note has no way to stop.
