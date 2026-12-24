# Dining philosophers

**Expected text.** Written from the rules of the problem, not from the program. When everyone takes the left fork first,
each fork has an owner before anyone wants a second one, so nobody eats and the time limit cancels all five. With the
lower number first, all five must have their 10 meals. The table must have 5 forks at the end of both dinners. The text
"The async block was cancelled." is the one that the documentation gives. The output was the same in 30 native runs and
30 interpreted runs, with random pauses.

## Defects at commit 6a311d2, fixed in c4698bf

1. **Cancelling a promise made from several stops the program.** The documentation says that a promise that something
   cancelled does not stop the program when nothing awaits it. That is true for one block. It is not true for `all of _`
   or `race of _`, in the interpreter and in native programs:

   ```text
   shell {sleep} Nothing {wait 60_000 milliseconds}.
   shell {main} Nothing {
     [1, 2] map async {sleep} → sleepers.
     all of sleepers → everyone.
     cancel everyone.
     wait 5 milliseconds.
     print (TerminalText of "after a wait")
   }.
   ```

   It ends with "An exception stopped the program: The async block was cancelled." The solution cancels
   `all outcomes of _`, which never fails.
2. **`map async` cannot give each block its own exclusive value.** With `Exclusive of (Struct [...]) → Fork.`, the call
   `(forks) map async {use _}` gives "This can use a Fork while something else uses it", although each block receives
   another item. The solution maps numbers and makes each fork inside its block.

## Missing

- Shell code cannot convert a value to a named type. After `Queue of Fork → Place.`, the last line `Place of place` gives
  "Shell code cannot transform data". A core function could do it, but the solution writes `Queue of Fork` everywhere.

## Hard to find in the documents

- Nothing in the language guide or in the list of functions says how to use a queue. `espuki search <program> queue` and
  `tests/programs/queues.espuki` do. `espuki search` also lists no results while the program has an error.
