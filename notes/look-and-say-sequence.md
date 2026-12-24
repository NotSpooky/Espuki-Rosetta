# Look-and-say sequence

The page gives the first members, up to 111221. A Python script of ours, with `itertools.groupby`, computed the 12 members of the
expected text. The lengths of members 30, 40 and 50 (4462, 63,138 and 894,810) are also equal in both programs.

`counted runs of _` of the module "algorithms" groups the digits. The native program gives 50 members in 0.17 s with 100 MB,
and 60 members in 2.6 s with 1.4 GB, where the last member has 12.7 million digits. We did not look for what uses that memory.

## Defect of speed at commit 6a311d2, fixed in 3640a67: adding to the end of a text in a fold copies the text each time

We also wrote the grouping by hand, with a fold that adds each group to a text. It took 6.7 s for 50 members, 40 times more than
the version above. This is enough to repeat it:

```text
core {built NaturalNumber $size} U8String {(0 until size) fold from "" {(_ $accumulated) joined with "ab"}}.
```

It takes 1.07 s for 200,000 turns and 4.8 s for 400,000, so the time grows with the square. The same fold with `followed by ["ab"]`
on a list and `separated by ""` at the end takes 0.01 s. `followed by` changes a list in place, and `joined with` seems never to do so
for a text. Nothing in the documents that we read warns about it. The solution makes a list and joins it once.

## Misleading: the error of shell code hides the limit of compile-time steps

`print (TerminalText of ((first 12 members from "1") separated by "\n"))` in `main` compiles, because it runs at compile time. With 40
members it stops with "Shell code cannot transform data, so this expression must move into a core function". The cause is the limit
of 1,000,000 steps. The same call in a core function gets a note that says so. The error in shell code should say it too.

## Defect or missing: `map` with a block on constants in shell code

```text
shell {main} Nothing {print (TerminalText of (["a", "bc"] map {U8String of (length of _)}; separated by " "))}.
```

It gives the same error, although every value is known at compile time and `["a", "b"] separated by ""` is accepted there.
The guide says that shell code can transform constants. Put the `map` in a core function.
