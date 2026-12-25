# Arithmetic evaluation

A Python script (`files/arithmetic-evaluation/exp_arith.py`) made the expected trees and values with the parser of Python. I wrote
the problems and their positions by hand. The minimal examples are in the same folder.

## Defects

- Solved in e55d909: the rest of a list, `items without first 1`, was a copy. A parser that kept the rest of the tokens after
  each part (`files/arithmetic-evaluation/arithmetic-with-copies.espuki`, and `files/arithmetic-evaluation/long-expression.espuki`
  for the measurements) needed 3.5 s and about 3 GB (estimated) for 20,000 additions. It now takes 0.02 s and 20 MB, the same as
  the solution, which keeps one list and the index of the next token.
- `format` breaks a long signature but keeps some long definitions on one line. For
  `core {no Type $wanted because Cause $cause at ...} (attempt of wanted) {...}` it gives a line of 169 characters.

## What is missing

- Nothing passes a problem on. Each step that can fail needs a `match` whose `$failed` arm builds the same problem
  again, so a parser becomes a pyramid of matches. I wrote a generic function, `_ then {...}`, that runs the block only
  for a valid value. The compiler finds both of its types from the block. It would fit in the standard library.
- `Sum` variants without data need `Cause [$divisionByZero (nothing)]`, and there is no shorter form.
- Nesting stops at 100,000 calls. The first parser failed with 60,000 parentheses, with a clear message.

## Hard to find

- `(_ $first) $item is in a number` fails, and the error shows the parentheses that it needs.
- `numbered items` fails and `items numbered` works. The error names the right pattern.

The recursive tree, the parser with typed problems, and the evaluation worked the first time that they compiled.
