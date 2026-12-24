# Merge sort

Expected text: a Python script of mine sorts the same values, and their positions by value, with `sorted`, which keeps equal
items in order. A separate program also compared the result with `sorted _` for the lengths 0 to 60 with many equal numbers,
and for random lists of up to 800,000 numbers. 100,000 random integers take 0.02 s in a native program.

The programs of these notes are in `files` and `../findings`.

## Missing: a cheap way to take the first item off a list

The task takes the first item off a list and goes on with the rest. The direct code is:

    (first of items) match [$none {total}, $some {total of (items without first 1) onto (total plus _)!}]

`items without first 1` takes time in proportion to the length, also when it changes the list in place. In
`files/merge-sort/take-first.espuki`, a walk takes 0.33 s for 100,000 items, 1.4 s for 200,000 and 5.8 s for 400,000. A merge sort written
that way (`files/merge-sort/merge.espuki`) took 0.34 s, 1.35 s and 5.6 s for the same lengths.

- `espuki copies` says that "none of them copies the value", so the tool for this kind of problem does not show it.
- The documents that I read do not give the time of `_ without first _`.
- Instead, the merge keeps the lists whole and passes two positions, as the module "algorithms" does. That needs two more
  parameters and `at`, where the language prefers operations without positions.

## Weak: the fast form has no proof

- For the slow form, `espuki prove` proves that the merge keeps the length, and with `given` that the sort does too
  (`files/merge-sort/prove_merge_given.espuki`). It does not prove that the result is in order.
- For the form with positions it proves nothing, because it does not see that a position that rises to the length ends the
  recursion (`../findings/prove-rising-position.espuki`, a walk over a list). So the choice is between a proof and a fast program.
- In `files/merge-sort/prove_merge_given.espuki` it also fails on a case that one step of the function decides: the merge of `[]` and
  `second` onto `[]` equals `second`.
