# Dijkstra's algorithm

Expected text: a Python script finds the costs with Bellman-Ford, another algorithm, and then the only edge that can be
the last one of each best path. The page gives the same five edges.

The frontier is the heap of `priority-queue.espuki`, imported with `only`, although that file has its own `main`. A grid
of 200 x 200 nodes (159200 edges) takes 0.26 s natively, with the making of the graph and its text names, and the sum
of all its costs is the one of a Python version.

## Defect at commit 6a311d2, fixed in 62c5182
**A lookup through a function makes each change of a list in a map copy the list, and nothing reports it.** Grouping
edges by node took quadratic time for a node with many edges: 10000, 20000 and 40000 edges took 0.11, 0.48 and 2.7 s.
```text
Map [$key NaturalNumber, $value (List of NaturalNumber)] → Groups.
core {group of NaturalNumber $key in Groups $groups} (List of NaturalNumber) {
  groups at key; match [$none {[]}, $some {_}]
}.
core {grouped (List of NaturalNumber) $numbers} Groups {
  numbers fold from (Groups of []) {
    _ → step.
    (step $accumulated) with 0 as ((group of 0 in (step $accumulated)) followed by [step $item])
  }
}.
```
- In a program of this shape, 50000, 100000 and 200000 numbers take 0.4, 1.7 and 6.2 s. With the `at` and its `match`
  written in the block of the fold instead of in `group of _ in _`, 100000 numbers take 0.002 s.
- `espuki copies` says "none of them copies the value" for the slow program. `→ mut known` on the list compiles too,
  although `mut` must refuse a change that copies.
- The function is what the DRY rule asks for, so this is easy to write. The solution writes the lookup in the fold.

## Missing
- **Structs cannot be keys of a map**: "The keys of a map must be numbers, characters or U8String texts, but $key is
  Point." The grid test had to write each `Point` as a text such as "12,7".
- **There is no `map has key` and no lookup with a default.** The code repeats
  `match [$none {false}, $some {true}]` and `match [$none {[]}, $some {_}]`.
- The queue gives the largest priority first, and there is no direct way to turn a number around: the cost becomes
  `((Integer of 0) minus (Integer of total)!)!`.

## Good
The error for `after []` in a call named the exact fix: "`LastEdges of _` around the fourth value would match".
