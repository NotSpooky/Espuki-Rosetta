# Rosetta Code tasks in Espuki

Solutions of tasks from [Rosetta Code](https://rosettacode.org) written in Espuki. They are examples of the language on
well-known problems, and we also use them to test the compiler with many kinds of programs.

- `tasks/<name>.espuki` is the solution. The first lines have the address of the task and what it asks for.
- `expected/<name>.txt` is the output that the program must print, taken from the task or calculated separately.
- `notes/<name>.md` explains how we checked the expected output and what was difficult to write in Espuki.
- `findings/` has the problems that we found in the language, with short programs to reproduce them.

## Checking the solutions

You need the `espuki` compiler at commit 7f4dbfb or newer.

```sh
./check.sh <path of espuki>             # every task
./check.sh <path of espuki> 100-doors   # only the named ones
```

The script builds each program, runs it natively and in the interpreter, and compares both outputs with the expected one.

We wrote the solutions for this repository. None of the code comes from Rosetta Code.
