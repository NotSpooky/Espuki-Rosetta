# Rosetta Code tasks in Espuki

Solutions of tasks from [Rosetta Code](https://rosettacode.org) written in Espuki. They show how the language solves
well-known problems, and they test its compiler with programs of many kinds.

- `tasks/<name>.espuki` is the solution. It starts with the address of the task and what the task asks for.
- `expected/<name>.txt` is the output that the program must print. It comes from the task or from a separate calculation.
- `notes/<name>.md` says how the expected output was checked and what was difficult to write in Espuki.
- `findings/` has the problems found in the language, with short programs that repeat them.

## Checking the solutions

The solutions need the `espuki` compiler of the commit dd00b39 or a newer one.

```sh
./check.sh <path of espuki>             # every task
./check.sh <path of espuki> 100-doors   # only the named ones
```

The script builds each program, runs it natively and in the interpreter, and compares both outputs with the expected one.

The solutions were written for this repository. None of the code comes from Rosetta Code.
