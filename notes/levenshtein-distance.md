# Levenshtein distance

The page gives 3 for "kitten" and "sitting", and 8 for "rosettacode" and "raisethysword". A Python script of ours computed
every line of the expected text and agrees with both numbers. On random texts, some with characters outside ASCII, the native
program gave the distances of that script for 1000 and 2000 characters.

Speed of the native program, for two random texts of the same length: 0.04 s for 2000 characters, 0.25 s for 5000 (the same
with characters outside ASCII) and 1.06 s for 10,000, always with about 10 MB. The interpreter takes 2.3 s for 1000 characters.

`import "algorithms".` already has `edit distance from _ to _`. The solution writes the algorithm to test the language.

## Missing: a named list does not take a list literal

We wanted a name for the type of a row:

```text
List of NaturalNumber → Distances.
core {grown Distances $row} Distances {row followed by [1]}.
```

Error: "Both lists must have the same type, but the first is a Distances and the second a List of Integer."
The literal could become a `Distances`, as it does in `Distances of [1]`. We used `List of NaturalNumber` without a name.

## Missing: list literals do not convert to a list of structs

We wanted a table of examples, `[[$source "kitten", $target "sitting"], ...]`, given to a function or a variable of type
`List of Pair`. One such literal converts to `Pair`, but a list of them does not:

```text
Struct [$first U8String, $second U8String] → Pair.
core {seconds of (List of Pair) $pairs} U8String {pairs map {_ $second}; separated by ","}.
core {report} TerminalText {TerminalText of (seconds of [[$first "a", $second "b"], [$first "c", $second "d"]])}.
```

Error: "No function matches `seconds of [[$first TextLiteral, ...". Writing `Pair` before each item works. We call a function
with two texts for each example.
