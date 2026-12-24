# Sudoku

**Expected text.** `files/sudoku/sudoku.py`, a Python script, tries every digit that fits, so it counts all the solutions of the puzzle:
there is exactly one. It then checks each row, column and box of it, and that the digits of the puzzle are still there.

**Speed.** The puzzle needs 18,936 grids in the script. The solution takes 0.02 s natively and 4 s in the interpreter,
200 times more. I also tried an empty grid, a puzzle with a repeated digit and one without a solution: all end at once
with the right text.

## Difficulties

Defects:

- `(Grid?) of grid` fails with `There is no conversion from Grid to Grid?.`, but `(Integer?) of number` works, and so does
  `grid → (Grid?) name`. It happens with any named struct type:
  `Struct [$a Integer] → J. core {t} J? {J [$a 1] → j. (J?) of j}.` I wrote `(Grid?) [$some (empty grid)]`.
- `U8String of [letter]` fails with `There is no conversion from [Char] to U8String.` when `letter` is a Char, but
  `U8String of ((List of Char) of [letter])` works. The type `[Char]` in the message is not one that code can write.
  Here `U8String of letter` was enough.
- The guide (`espuki guide`, and `LanguageGuide.md`) lists `Set of T` among the basic types, but the compiler says
  `There is no type named Set.`

Missing:

- A computed list of pairs does not become a map:
  `(1 through 3) map {[$key _, $value 5]} → pairs. (Map [$key Integer, $value Integer]) of pairs` fails with
  `There is no conversion from List of [$key Integer, $value Integer] to Map [$key Integer, $value Integer].` It works when
  the block writes `(Struct [$key Integer, $value Integer]) [$key _, $value 5]`, but the message does not say so, and the
  two types look the same in it. I built the map with a `fold`.
- Nothing replaces the item at a position of a list (`items with 1 as 7` only works for maps), so a grid that changes has to
  be a map. For Sudoku a map from places to digits is good anyway.
- The first result of a block that gives an optional (see the notes of n-queens).

Hard to find in the documents: a name for a type that stays equal to it. `Bounded [...] → Digit` makes a new type that needs
conversions for arithmetic. A function without parameters, `core {digit} Type {Bounded [...]}`, gives the short name that I
wanted, with parentheses in each use: `(digit)`.
