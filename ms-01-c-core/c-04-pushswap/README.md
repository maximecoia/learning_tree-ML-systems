*This activity has been created as part of the 42 curriculum by mcoia, mchambon*

# push_swap

## Description

push_swap sorts a list of distinct integers with two stacks, `a` and `b`, and a fixed set of eleven operations: `sa sb ss pa pb ra rb rr rra rrb rrr`. The program reads the numbers as arguments, with the first one on top of `a`. It prints the shortest sequence of operations it can find that leaves `a` sorted in ascending order and `b` empty. The goal is to sort with as few operations as possible.

This version has four strategies. Three classic algorithms cover three complexity classes: O(n²), O(n√n) and O(n log n). An adaptive mode measures how disordered the input is before any move, then picks the strategy that fits.

## Instructions

### Compilation

```sh
make        # builds ./push_swap with cc -Wall -Wextra -Werror
make clean  # removes the object files
make fclean # removes the object files and the binary
make re     # fclean, then all
```

A second `make` does nothing: there is no relink.

### Usage

```sh
./push_swap [--simple | --medium | --complex | --adaptive] [--bench] <numbers...>
```

Options come before the numbers.

- With no option, the adaptive strategy runs.
- `--simple`, `--medium` and `--complex` force one strategy. `--adaptive` forces the default.
- `--bench` prints five lines on stderr after the sort: the measured disorder, the strategy and its class, the total count and the count of each operation. stdout stays clean, so a checker can still read it.

Behaviour on edge cases:

- No argument: nothing is printed, exit code 0.
- Already sorted input: nothing is printed, exit code 0.
- A non integer, a value outside the int range or a duplicate: `Error` followed by a newline on stderr, exit code 1.

### Examples

```sh
$ ./push_swap 2 1 3 6 5 8 | wc -l
14
$ ./push_swap --bench 4 67 3 87 23 > /dev/null
[bench] disorder: 40.00%
[bench] strategy: Adaptive / O(n√n)
[bench] total_ops: 9
[bench] sa: 0 sb: 0 ss: 0 pa: 2 pb: 2
[bench] ra: 4 rb: 0 rr: 0 rra: 1 rrb: 0 rrr: 0
```

Check a result with the checker given with the subject. Under bash:

```sh
ARG=$(shuf -i 0-99999 -n 500 | tr '\n' ' ')
./push_swap $ARG | ./checker_linux $ARG
./push_swap $ARG | wc -l
```

Under zsh, `$ARG` is not split into words. Use an array instead: `ARG=($(shuf -i 0-99999 -n 500))`, then `"${ARG[@]}"`.

## Algorithms

### Preparation shared by all strategies

Each value is replaced by its rank, from 0 to n-1, before any move. The order stays the same, so the operations stay the same. Ranks make the chunk bounds and the quicksort pivots simple. Ranking is a double loop, O(n²) comparisons, but it prints no operation. Only operations count for the grade.

In adaptive mode, inputs of five numbers or fewer go to the simple strategy. A forced `--medium` or `--complex` still runs its own algorithm, whatever the size.

### Disorder, the metric

The disorder is the share of pairs `i < j` where the value at `i` is greater than the value at `j`. These pairs are called inversions. A sorted list gives 0. A reversed list gives 1. A random list gives about 0.5.

It is computed once, on the input, before any move. Counting every pair costs O(n²) comparisons and O(1) memory.

The thresholds are compared on integers, with no floating point:

| Regime | Rule | Integer test |
|---|---|---|
| low | disorder < 0.2 | `mistakes * 5 < pairs` |
| medium | 0.2 ≤ disorder < 0.5 | `mistakes * 2 < pairs` |
| high | disorder ≥ 0.5 | otherwise |

The `--bench` line prints the class of the measured regime.

### Simple: minimum extraction, O(n²)

While `a` holds more than three numbers and is not sorted, the smallest number is brought to the top by the shorter rotation, `ra` or `rra`, then pushed to `b` with `pb`. The last three numbers are sorted in place in at most two operations. Then `pa` brings everything back, smallest last, so `a` ends sorted.

Each extraction can cost up to n/2 rotations, for n extractions: O(n²) operations. Memory is O(1) on top of the two stacks.

### Medium: chunks, O(n√n)

The window size is `1.5 × ⌈√n⌉` ranks: 15 for 100 numbers, 34 for 500. A counter `pushed` holds how many numbers already went to `b`. The program walks `a`:

- if the top rank is at most `pushed + window`, it is pushed to `b` with `pb`;
- if that rank is also at most `pushed`, `rb` sends it to the bottom of `b`;
- otherwise `ra` moves on.

Small ranks gather at the bottom of `b` and large ranks near the top. Then the largest number of `b` is brought to the top by the shorter rotation and pushed back with `pa`, until `b` is empty.

The window slides by one rank per push, so each element of `a` is passed over about √n times: O(n√n) operations. Because `b` is grouped by rank, the largest number is never far from an end, which keeps the pushback cheap. Memory is O(1) on top of the stacks.

### Complex: quicksort on ranks, O(n log n)

The program sorts a part: the ranks `low` to `low + count - 1`, on top of one stack. The pivot is the middle rank, `low + count / 2`, so no search is needed. On `a`, one sweep of `count` operations pushes each rank under the pivot to `b` with `pb` and rotates the others with `ra`. Then `rra` brings the kept ranks back to the top, unless they fill `a`. The upper half is split again on `a`, and the lower half is split on `b` the same way, with `pa` for ranks at or above the pivot and `rb` for the others. A part of two on `a` is fixed with `sa`. A part of one on `b` comes back with `pa`.

Each split halves its part, so there are about ⌈log₂ n⌉ levels, and each level moves every number a bounded number of times: O(n log n). Because the pivot is a rank, every part splits into two exact halves, and the count barely depends on the input order. Memory is O(1) on top of the stacks, plus O(log n) nested calls.

### Adaptive

The adaptive mode reads the regime of the measured disorder:

- **low disorder:** most of the list is already in order. One sweep keeps an increasing run in `a` and pushes the rest to `b`. Then each element of `b` is inserted at its place in `a`. The element chosen each time is the cheapest one, counting shared rotations as `rr` or `rrr`. A last rotation puts the smallest number on top. On a nearly sorted list, `b` stays small, so the cost stays close to O(n): 500 numbers with ten neighbours swapped, disorder 0.01%, took 1018 operations. In the worst case it is O(n²) operations.
- **medium disorder:** the chunk strategy, O(n√n).
- **high disorder:** the quicksort strategy, O(n log n).

Why these thresholds. Below 0.2, few elements are out of place, and moving only those beats any full sort. Between 0.2 and 0.5, chunks still exploit the existing order and stay cheaper than the quicksort at both sizes. From 0.5 on, the input looks random and the quicksort gives a cost that barely depends on the input.

### Measured results

Each strategy ran on the same 20 random inputs per size. Every output was replayed and left `a` sorted and `b` empty. The table gives the worst count observed.

| Strategy | 100 numbers | 500 numbers |
|---|---|---|
| simple | 1565 | 34337 |
| medium | 613 | 5121 |
| complex | 819 | 5788 |
| adaptive | 819 | 5788 |

The quicksort barely depends on the input order: from 808 to 819 operations at 100 numbers, from 5769 to 5788 at 500.

Against the subject thresholds:

- 100 numbers: pass under 2000, good under 1500, excellent under 700.
- 500 numbers: pass under 12000, good under 8000, excellent under 5500.

The adaptive mode reaches "good" at both sizes. The reason is the disorder of random input. It ranged from 0.44 to 0.58 at 100 numbers and from 0.47 to 0.52 at 500. Inputs at 0.5 or more go to the quicksort: 8 of 20 at 100 numbers, 11 of 20 at 500. Forced with `--medium`, the chunk strategy reaches "excellent" at both sizes on the same inputs.

### Memory

The program allocates two arrays of n ints for the stacks, plus the array of parsed values. Output goes through a fixed 4096-byte buffer, flushed when full and at the end. Total memory is O(n). Every allocation is freed before exit, on success and on error.

## Resources

- The push_swap subject, version 1.2, and its checker.
- Donald Knuth, *The Art of Computer Programming*, volume 3, *Sorting and Searching*: inversions as a measure of disorder.
- Quicksort: https://en.wikipedia.org/wiki/Quicksort
- Inversion count: https://en.wikipedia.org/wiki/Inversion_(discrete_mathematics)

### Use of AI

Claude was used as a tutor, to explain concepts: the two stacks and the eleven operations, inversions as a measure of disorder, and how chunk sorting and quicksort grow with n. It did not write the code. Every source file was written by hand.

## Contributions

- **mcoia:** argument parsing, errors and ranking (`parse.c`, `main.c`), the eleven operations (`ops.c`), the disorder metric and its integer thresholds (`disorder.c`), and the chunk strategy (`medium.c`), the one that reaches "excellent" at both sizes, and the measures on random inputs.
- **mchambon:** the simple and quicksort strategies (`small.c`, `complex.c`), the rotation costs (`rotate.c`), the adaptive strategy and its selection in `main.c` (`adaptive.c`), and the output buffer and bench (`output.c`, `bench.c`).

We wrote this README together. Both of us read and can explain every file.
