# Knight's tour

**Expected text.** A tour has many valid answers. `files/knights-tour/knight.py`, a Python script with its own search, uses the same rule (the
square with the fewest ways out first, ties by file and then rank) and gives the text for d1. A separate function checks
that each number from 1 to 64 is there once, that 1 is at the start and that each move is legal. I ran both on what the
program prints for all the 64 starting squares: all are legal and equal to the ones of the script.

**Search that goes back.** From 61 squares the rule never fails. From d1 it finds 93 dead ends, from g2 238 and from d4
67,707. The program starts at d1 by default to show it.

**Speed.** d4 takes 0.2 s natively and 21 s in the interpreter, 100 times more. The other squares take about 2 ms.

## Difficulties

Missing:

- A struct cannot be the key of a map: `The keys of a map must be numbers, characters or U8String texts, but $key is Point.`
  Example: `(Map [$key Point, $value Integer]) of []` with `Struct [$x Integer, $y Integer] → Point.` A map from squares to
  turns was my first design. A list of squares with `contains` replaced it, which is enough for 64 squares. For large grids
  each program has to turn a place into a number by hand.
- `list at index` does not take a bounded integer, although one from 0 up always fits in a NaturalNumber:
  `["a", "b"] at (place minus 1)`, where `place` is a `Bounded [$minimum 1, $maximum 2]`, needs
  `(NaturalNumber of (place minus 1))`. The error names that conversion, so it was quick to solve.
- The first result of a block that gives an optional, and the values of a list of optionals (see the notes of n-queens).

Defect or missing, hard to tell from the documents:

- The numbers of a list literal do not become bounded inside a `map`: `[1, -2] map {Jump [$files _]}`, where `$files` is a
  `Bounded [$minimum -2, $maximum 2]`, says that `_` is an Integer. The solution compares distances and needs no jumps.

What worked well: `Bounded` coordinates subtract and multiply without checks, the generic `first result for _ of _` found
both of its types in a block that calls the function around it, and constructors make an illegal tour impossible.
