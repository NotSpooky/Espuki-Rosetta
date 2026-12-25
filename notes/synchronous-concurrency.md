# Synchronous concurrency

**Expected text.** The same five lines written with `printf`, and the count of `grep -c ''`. The output was the same in 30
native runs and 30 interpreted runs. With a missing file, the program stops with a clear exception, both units end, and
its temporary file is not left behind.

**The input file.** The program writes `/tmp/synchronous-concurrency-<time>-input.txt` and deletes it in a `finally` block.
It does not use the name `input.txt`, because that could replace a file of the person who runs it.

## Slow at commit 6a311d2, fixed in e55d909

- **Walking over a list in shell code takes quadratic time.** Shell code has no loop over a list, so a function calls
  itself with `list without first 1`:

  ```text
  core {rest of (List of Integer) $list} (List of Integer) {list without first 1}.
  shell {send (List of Integer) $list to (Queue of Integer) $target} Nothing {
    (first of list) match [$none {nothing}, $some {put _ in target. send (rest of list) to target}]
  }.
  ```

  This solution takes 0.04 s for 20,000 lines, 0.3 s for 80,000 and 4 s for 320,000. `espuki copies` does not list the
  recursive call as a copy. The solution keeps the simple form, since its file is short.

## Missing

- `lines map async {put _ in target}` could be the loop, but it gives a list of `Nothing` values. The code must use that
  list or give it a name that nothing uses, and both are warnings. `await (all [$a {...}, $b {...}])` has the same problem
  when no block gives a value: "Expected a Nothing, but this is a Struct [$a Nothing, $b Nothing]". The solution awaits
  the two blocks one after the other.
- No function reads a file line by line. The choices are `read file _`, which gives the whole text, or bytes from a
  stream. The reading unit reads the whole file and then sends one line at a time.
- A queue has no limit of size, so a fast reading unit does not wait for the printing unit.

## Hard to find in the documents

- Queues are not in the language guide (see the notes of the dining philosophers). `Deferred of T` inside a message was
  easy to find and worked at the first try.
