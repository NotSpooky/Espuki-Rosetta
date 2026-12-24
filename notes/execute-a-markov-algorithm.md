# Execute a Markov algorithm

The expected text has the five results that the page of the task gives. The sixth example, a line without an arrow, is
mine, and I wrote its result by hand. The other programs are in `files/execute-a-markov-algorithm` and `../findings`.

## Defects

- `format` turns a text written over several lines into one line with `\n` in it (`../findings/longtext.espuki`). The parser accepts
  `"A -> apple` and `B -> bag"` on two lines, but the usual form is `"A -> apple\nB -> bag"`, so a ruleset would be one
  very long line. I wrote each ruleset as a list of lines with `separated by "\n"`.
- An error blames the wrong thing when a type function has a word with the name of a parameter (`../findings/clash.espuki`). In
  `core {rules in U8String $ruleset} (parsed ruleset) {...}`, with `core {parsed ruleset} Type {...}`, the definition has
  no error. Its caller gets "`rules in U8String` needs the value of `ruleset` while the program is compiled". I renamed
  the function to `reading`.

## What is missing

- No function replaces the first occurrence of a text in another one, or tells whether a text contains another one. The
  module `algorithms` does it for lists, so the program works on `List of Char` with `position of _ in _` and
  `_ split around _`. `split by` finds texts, but an empty pattern fails its assertion, and Markov rules can have one.
- No short way to ask whether an optional has a value. `found equals (nothing)` gives "Only values of the same type can
  be compared, but these are a NaturalNumber? and a Nothing" (`files/execute-a-markov-algorithm/optional-equals-nothing.espuki`). I wrote
  `found match [$none {false}, $some {true}]`. `found equals ((NaturalNumber?) of (nothing))` also compiles.

## Speed

I ran ruleset 4 with larger numbers (`files/execute-a-markov-algorithm/big.espuki` and `files/execute-a-markov-algorithm/big14.espuki`). A Python script did the same work.

| Multiplication | Rewrites | Native | Interpreter |
| --- | --- | --- | --- |
| 14 by 14 | 3,298 | 0.015 s | 6 s |
| 30 by 30 | 29,386 | 0.48 s | stopped after 2 minutes |

Python takes about 0.1 s for both of them and the example of the task together.
