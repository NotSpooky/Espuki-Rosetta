# Quicksort

Expected text: a Python script of mine sorts the same values with `sorted`. A separate program also compared the result
with `sorted _` for the lengths 0 to 60 with many equal numbers, and for random lists of up to 800,000 numbers.

Time, native, random integers: 0.014 s for 100,000 and about 0.2 s for 800,000. The generic function was easy: `Ordered` of
the module "algorithms" also accepts a type of the program that defines `_ less than _`.

## Missing or weak: proofs of a sort

The programs of these notes are in `files` and `../findings`.

- `espuki prove` does prove that the two parts around a pivot have all the items (`files/quicksort/prove-parts.espuki`), for all lists.
- It proves nothing about this solution. It answers "does not know whether every call of {quicksorted (List of Integer)}
  ends without a failure". It does not find that keeping the items below the middle one always leaves an item out.
- With the first item as the pivot, it proves that the sort ends. It does not prove that the length stays the same or
  that the result is in order.
- The proof of the length with `given` for both parts gave no answer in 55 s (`../findings/prove-does-not-end.espuki`). The command
  prints nothing while it works, so nothing says which property takes the time. This looks like a defect.

## Hard to find

- Nothing important. `items at (length of items) divided by 2` needs parentheses, and the error shows both ways to write
  them.
