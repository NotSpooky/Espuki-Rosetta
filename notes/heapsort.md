# Heapsort

Expected text: a Python script of mine sorts the same values with `sorted`. A separate program also compared the result with
`sorted _` for the lengths 0 to 60 with many equal numbers, and for random lists of up to 200,000 numbers.

The programs of these notes are in `files` and `../findings`.

## Speed

The heap is a list that changes in place, with `_ with _ as _`, which exists since the commit dd00b39. For numbers that look
random, a native program takes 0.02 s for 100,000, 0.1 s for 400,000 and 0.28 s for 1,000,000. Before that commit the heap
was a map from each position to its item, and 400,000 took 5.2 s.

## Missing: a proof of the whole sort

`files/heapsort/prove-heap.espuki` has the same functions for integers. `espuki prove` proves that a swap keeps the length of
the list. It does not prove that the whole sort does, because it does not see that `sift down` ends: the position goes
from `i` to a child, `2 i + 1` or `2 i + 2`, until it passes the size. It does see it for a position that goes up by one.
