# Topological sort

Expected text: a Python script takes the ready names in waves from `graphlib.TopologicalSorter` of its standard library,
each wave in alphabetical order. For the second table (`dw04` added to `dw01`, as the page suggests), it lists the names
that never get ready, and checks that only `dw01` and `dw04` can reach themselves. A cycle can start at any of its names,
so the script follows the rule of the program for that: the name after as many steps as there are names without a place.

The algorithm is Kahn's. Depth-first search gives the cycle more directly, but it calls itself once for each library of
a chain, and at most 100000 calls can run one inside another. Kahn's has no such limit here.

Natively, with the reading of the table: a chain of 40000 libraries takes 0.15 s, a cycle of 40000 takes 0.22 s, and
40000 libraries with 3 dependencies each take 0.47 s. The interpreter needs 0.5 s for a chain of 10000.

`tests/programs/order.espuki` of the compiler has another version of the algorithm. It searches all the waiting names
for the next one, so its time grows with the square of their number, and it lists the names that wait, not a cycle.

## Defect in the documents
**`espuki guide` lists `Set of T` among the basic types, and it does not exist**: "There is no type named Set."
```text
core {names} (Set of U8String) {(Set of U8String) of ["b", "a", "b"]}.
```
The solution uses `Map [$key U8String, $value Nothing]`, which reads worse: adding an item is `with name as (nothing)`, and
asking for it is `members at name; match [$none {false}, $some {true}]`.

## Missing
- A map has no `has key` and no lookup with a default, so the same `match` appears again and again.
- A map cannot give its keys alone (`entries of map; map {_ $key}` does it).

## Hard to find
- `with name as nothing` does not match, because a function without parameters needs parentheses inside a call. The error
  shows the right call, so it took one try.

The rest was easy. The sum type for "an order or what prevents it", the texts with several lines, and `sorted`, `without
repeats` and `difference of _ and _` of the module "algorithms" all worked at the first try.
