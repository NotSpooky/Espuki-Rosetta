# Priority queue

Expected text: a Python script sorts the five tasks of the page, and takes the same 50000 generated priorities out of a
`heapq`. It checks them against `sorted` before it writes the line.

The queue is a leftist heap that works for any type of item. Natively it adds, takes and checks 50000 items in 0.07 s and
1000000 in 3.9 s. The interpreter needs 8.5 s for the 50000.

## Missing
1. **A parametrized type cannot hold itself**, so the usual generic tree or heap has no direct form:
   ```text
   core {Heap of Type $itemType} Type {
     Sum [$empty Nothing, $node (Struct [$item itemType, $rest (List of (Heap of itemType))])]
   }.
   ```
   "This always fails when it runs: At most 100000 calls can run one inside another, and this call would go past that."
   The message does not say that the type holds itself. Instead, the type takes the type of its parts as a second
   parameter, and each use closes the circle: `QueueOf U8String with parts TaskQueue → TaskQueue.` This works well, also
   from another file (Dijkstra's algorithm imports it). It has two costs. Every item type needs a definition of its own,
   and a function cannot find the item type, because `(QueueOf (Type $itemType) with parts (Type $queueType)) $queue` does
   not match a `TaskQueue`. The functions take any `(Type $queueType)`, so their signatures say less.
2. **A list has no operation that changes the item at an index**, so a binary heap in a list, the usual one, is not
   possible in logarithmic time.
3. **A map has no operation for its first or last entry.** With one, `Map [$key Integer, $value (List of T)]` would be a
   good priority queue in a few lines. `first of (entries of queue)` makes the whole list each time. Adding and taking
   5000, 10000 and 20000 items took 0.04, 0.19 and 0.97 s, and the heap took 0.07 s for 50000.
4. **A list of struct literals does not convert to a list of a named struct.** After `Struct [...] → Edge.`,
   `(List of Edge) of [[$from "a", $cost 3]]` gives "There is no conversion from [[$from TextLiteral, $cost
   IntegerLiteral]] to List of Edge". `Edge of [...]` works for one item, and a struct type without a name works in a
   list. A table of data must repeat the name of the type in each row.

## Hard to find
- The empty value of a sum is `TaskQueue [$empty (nothing)]`. Without the parentheses, or as `[$empty]`, it is not a call.
- A function that makes a struct type without a name (`core {Type $t with its priority} Type`) cannot be used to find a
  type in a parameter. The error only says that "the functions with these words take arguments of other types". The guide
  explains it, but the error does not.
