# Heapsort

Expected text: a Python script of mine sorts the same values with `sorted`. A separate program also compared the result with
`sorted _` for the lengths 0 to 60 with many equal numbers, and for random lists of up to 200,000 numbers.

The programs of these notes are in `files` and `../findings`.

## Missing: change the item at a position of a list

I wanted `items with 1 as 7`, as maps have. The error is "No function matches `(List of Integer) with IntegerLiteral as
IntegerLiteral`" (`../findings/list-replace.espuki`), and I found no other function that does it. An algorithm that works in place, such
as this one, cannot use a list.

Instead, the heap is a map from each position to its item. It is a real heapsort, but each read and change of an item takes
time in proportion to the logarithm of the size. For random integers, a native program takes 0.7 s for 100,000, 2.1 s for
200,000 and 5.2 s for 400,000. The quicksort and the merge sort take about 0.02 s for 100,000.

## Defects in messages

- `(Map [$key NaturalNumber, $value Integer]) of entries` fails when a `map` made the entries with `[$key ..., $value ...]`:
  "There is no conversion from List of [$key NaturalNumber, $value Integer] to Map [$key NaturalNumber, $value Integer]"
  (`files/heapsort/map-from-pairs.espuki`). The document says that a map comes from a list of such structs, and the message does not say
  what is wrong. The block has to write `(Struct [$key ..., $value ...])` before each pair.
- The same cause gives "No function matches `[$count Integer, $total Integer] Symbol`" when a fold starts from
  `[$count 0, $total 0]` and reads `$count` (`files/heapsort/read-pairs-field.espuki`). The message should say that the value needs a
  struct type.
- `espuki copies` says that the change in `swap` can copy the heap, because the code reads two items of it before. The time
  grows as it should without such a copy, so the warning seems wrong.

## Missing: proofs with a map made from a list

`espuki prove` cannot show that the length stays the same (`files/heapsort/prove-heap.espuki`). It stops at the first step: "Proofs do not know
when this conversion fails", about the conversion of the entries to a map.
