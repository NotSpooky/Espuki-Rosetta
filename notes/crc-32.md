# CRC-32

Checked with `zlib.crc32` of Python, for the three texts and for 0, 1 and 10 million bytes from a generator.
Speed: 10 million bytes take 0.03 s natively, and 1 million take 1.2 s in the interpreter.

## Defect: compile-time evaluation computes a constant again for each item
The native code holds the table as a constant. But when the compiler runs the function for a constant text, it computed the
table again for each byte. The 43 letters of the task then passed the limit of 1,000,000 steps:
`note: This call was not computed at compile time because it needs more than 1000000 steps`.

    core {table} (List of Integer) {
      (0 until 100) map {(0 until 200) fold from _ {remainder of ((_ $accumulated) plus (_ $item))! divided by 1000}}
    }.
    core {sum until NaturalNumber $count} Integer {
      ((NaturalNumber of 0) until count) fold from 0 {((_ $accumulated) plus ((table) at (_ $item)))!}
    }.
    shell {main} Nothing {print (TerminalText of (U8String of (sum until 20)))}.

`sum until 5` compiles. `sum until 20` fails with `Shell code cannot transform data`, which does not name the real cause, the
limit of steps. It compiles when the table is a parameter. In the solution, `checksums of bytes → table.` before the fold
was enough.

## Smaller
- Defect or decision: `espuki format` writes `4_294_967_295` as `4294967295`, so long numbers lose their separators.
- Hard to find: the bytes of a text come from `utf8 bytes of _`, in the module "streams". `espuki search` on a program that
  does not import that module does not show it.
