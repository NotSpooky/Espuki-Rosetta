# Merge sort

Expected text: a Python script of mine sorts the same values, and their positions by value, with `sorted`, which keeps equal
items in order.

## Speed

The merge takes the first item off a list and goes on with the rest, as the task describes it. A program that makes numbers,
sorts them this way and compares them with `sorted _` takes 0.04 s for 100,000 and 0.34 s for 800,000 in a native program.

`_ without first 1` copies nothing since the commit e55d909. Before that, it took time in proportion to the list, and the
same program needed 0.35 s for 100,000 numbers. An earlier version of the solution passed positions to avoid it.

## Proofs

`files/merge-sort/prove-merge.espuki` has the same functions for integers.

- `espuki prove` proves that the merge keeps every item, by its count.
- It does not prove it for the whole sort, because it does not see that both halves are shorter than the list.
