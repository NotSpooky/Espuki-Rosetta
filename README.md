# Rosetta Code tasks in Espuki

This is a collection of tasks from [Rosetta Code](https://rosettacode.org), solved in Espuki. If you are learning the language, you can use
them as examples. We also use them to test the compiler.

We wrote all the solutions ourselves, without using code from Rosetta Code.

## Contents

* `tasks/<name>.espuki`: the solution, with a link to the task and a short description at the top
* `expected/<name>.txt`: the correct output, from the task or calculated in some other way
* `notes/<name>.md`: how we checked the output, and anything that was difficult in Espuki
* `findings/`: problems we found in the language, with short programs to reproduce them

## Running the tasks

You will need the [`espuki` compiler](https://github.com/NotSpooky/Espuki).

```sh
./check.sh <path of espuki>             # every task
./check.sh <path of espuki> 100-doors   # only the named ones
```

Each program is run twice, as a native program and in the interpreter. Both outputs are compared with the correct one.
