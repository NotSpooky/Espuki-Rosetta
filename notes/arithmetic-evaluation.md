# Arithmetic evaluation

A Python script (`files/arithmetic-evaluation/exp_arith.py`) made the expected trees and values with the parser of Python. I wrote
the problems and their positions by hand. The minimal examples are in the same folder.

## Defects

- `items without first 1` copies the rest of the list, also when nothing else holds the list. Taking 200,000 numbers one
  by one from the front takes 1.4 s (`../findings/take-from-front.espuki`), and from the end 0.002 s (`files/arithmetic-evaluation/drain-back.espuki`).
- My first parser kept the rest of the tokens after each part, as `tests/programs/expressions.espuki` does. Each open call
  kept its copy (`files/arithmetic-evaluation/arithmetic-with-copies.espuki`, and `files/arithmetic-evaluation/long-expression.espuki` for the measurements). The solution keeps
  one list and the index of the next token, although the guidelines prefer code without indices.

  | Additions in the text | With copies | With an index |
  | --- | --- | --- |
  | 10,000 | 0.6 s, 775 MB | 0.01 s, 12 MB |
  | 20,000 | 3.5 s, about 3 GB (estimated) | 0.02 s, 24 MB |

- `format` breaks a long signature but keeps some long definitions on one line. For
  `core {no Type $wanted because Cause $cause at ...} (attempt of wanted) {...}` it gives a line of 169 characters.

## What is missing

- Nothing passes a problem on. Each step that can fail needs a `match` whose `$invalid` arm builds the same problem
  again, so a parser becomes a pyramid of matches. I wrote a generic function, `_ then {...}`, that runs the block only
  for a valid value. The compiler finds both of its types from the block. It would fit in the standard library.
- `Sum` variants without data need `Cause [$divisionByZero (nothing)]`, and there is no shorter form.
- Nesting stops at 100,000 calls. The first parser failed with 60,000 parentheses, with a clear message.

## Hard to find

- `(_ $first) $item is in a number` fails, and the error shows the parentheses that it needs.
- `numbered items` fails and `items numbered` works. The error names the right pattern.

The recursive tree, the parser with typed problems, and the evaluation worked the first time that they compiled.
