# Huffman coding

Rule for ties: of two nodes with the same weight, the one made first leaves the queue first. The characters start in the order
of their code points. The first node that leaves takes the 0.

Checked with a Python script that follows the same rule with `heapq`. It also checks what does not depend on the rule: no code
starts another one, the text comes back from its bits, and the 157 bits equal the sum of the joined weights computed without a
tree. Six other texts give the same output, among them an empty one and one with a single character, whose code is `0`.
Speed: a text of 975,000 characters takes 0.03 s natively and 1.1 s in the interpreter.

## Difficulties
Nothing blocked the task. The recursive type, `match` on it and the recursive functions worked as documented.
- Missing: the library has no priority queue. The solution keeps a sorted list and finds the place of a new node with
  `boundary in _ where _`. Adding a node copies the list, which is fine for the few characters of a text.
- My mistake: `_` in a second statement of a block. The error says to write `_ → name.` first, which solved it.
