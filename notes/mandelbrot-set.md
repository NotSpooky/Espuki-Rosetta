# Mandelbrot set

The task gives no output. A Python script (`files/mandelbrot-set/exp_m.py`) made the expected drawing with the complex
numbers of Python, and the program prints the same characters.

## Speed

I counted the steps of 1000 by 1000 points with at most 1000 steps for each one, 214,623,679 steps in total. The four
programs are in `files/mandelbrot-set` and `../findings` and give the same total.

| Program | Time |
| --- | --- |
| C (`files/mandelbrot-set/speed.c`) | 0.39 s |
| C with a range check after each operation (`files/mandelbrot-set/speedchk.c`) | 0.46 s |
| Espuki with two Float64 parameters (`../findings/loop-with-numbers.espuki`) | 0.70 s |
| Espuki with a `Complex` struct (`../findings/loop-with-struct.espuki`) | 1.48 s |

- Defect: a struct of two numbers that a tail call carries makes the loop twice as slow as the same two numbers in
  separate parameters. I did not look for the cause in the native code. The solution keeps the struct because it is
  clearer and the drawing is small.
- The interpreter takes 0.9 s for the drawing of 61 by 25 characters.

## What is missing

- Arithmetic on Float64 is long to write, because each operation is a call in parentheses with its own `!`:
  `(((2.0 times (z $real))! times (z $imaginary))! plus (point $imaginary))!` is `2 * z.real * z.imaginary + c.imaginary`.
  The module `math` has `add`, `sub` and `mul`, which assert the range themselves, but the parentheses stay.
- No type for complex numbers in the standard library. The program needs only one struct for it.

Nothing was hard to find in the documents for this task.
