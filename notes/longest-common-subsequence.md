# Longest common subsequence

The page gives "1234" and "tsitest" for its two examples. A Python script of ours listed every subsequence of both texts of each
example and kept the longest common ones. Each of the four examples has only one answer, so the expected text does not depend
on how a program chooses. On random texts of 1000 and 2000 characters, the native program gave the lengths of the usual table in
Python.

Speed of the native program, for two random texts of the same length: 0.12 s for 2000 characters, 1.09 s for 5000 and 5.6 s
for 10,000, with 32 MB at most. The interpreter takes 3.8 s for 1000 characters. The rows keep subsequences that share their
starts, so the program needs neither the whole table nor indices to walk back through it. A separate chain of 3,000,000
links was built, read and freed in 0.28 s, so long chains are not a problem.

## Hard to understand: the error for a field of a literal

We wanted to go through a table of examples and read the fields of each one:

```text
core {report} TerminalText {[$first "a", $second "b"] → pair. TerminalText of (pair $first)}.
```

Error: "No function matches `[$first TextLiteral, $second TextLiteral] Symbol`. The functions with these words take arguments of
other types." A list of pairs is not a struct until something asks for a struct type, which the section "Literals" of
PROJECT_STRUCTURE.md explains. The error does not say it. It could say to write a struct type before the list.
A list of these literals does not convert to a `List of Pair` either (see levenshtein-distance.md). We call a function with two
texts for each example.
