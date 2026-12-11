# 0.2 — Write your own testbench

**Goal:** given only a spec, write a reference model and a testbench that catch every planted bug in a small design.

**Time:** about 60 minutes. **Steps:** P, N, R. **Read:** nothing from the book today.

---

## The idea

In 0.1 you were handed a working testbench. From now on, you write them. Today's design is a **saturating accumulator**. It is a close cousin of the MAC accumulators you already know, and it previews the overflow and saturation ideas of chapter 5.

How do you know your testbench is any good? A testbench that passes on the real design proves very little, because a testbench that checks nothing also passes. So we test the testbench with **mutants**. A mutant is a copy of the design with one small bug planted in it. Your testbench should **pass** on the real design and **fail** on every mutant. The share of mutants it catches is its score.

There are six mutants. Two are in `rtl/mutants/`, so you can practise. The other four are hidden. When you push, I run your testbench against them and tell you which ones survived.

0.1 felt easy, so this time the spec does **not** list the corner cases for you. Finding them is part of the exercise.

## The spec: `sat_acc`

Parameters: `DW = 8` (input width), `AW = 12` (accumulator width). Both `din` and `acc` are signed two's complement, so `acc` ranges from $-2^{AW-1} = -2048$ to $2^{AW-1} - 1 = 2047$.

| Port | Dir | Width | Meaning |
|---|---|---|---|
| `clk` | in | 1 | Clock. Everything happens on the rising edge. |
| `rst` | in | 1 | Synchronous reset, active high. Highest priority. |
| `clr` | in | 1 | Synchronous clear, active high. Works even when `en = 0`. |
| `en` | in | 1 | Accumulate enable. |
| `din` | in | DW, signed | Value to add. |
| `acc` | out | AW, signed | Accumulator value (registered). |
| `sat` | out | 1 | Registered flag: 1 if **this cycle's** update was clamped. |

On each rising edge, in priority order:

1. If `rst` is 1: `acc` becomes 0 and `sat` becomes 0.
2. Else if `clr` is 1: `acc` becomes 0 and `sat` becomes 0.
3. Else if `en` is 1: compute the exact sum $s = acc + din$. Then:
   - if $s > 2047$: `acc` becomes 2047 and `sat` becomes 1;
   - if $s < -2048$: `acc` becomes $-2048$ and `sat` becomes 1;
   - otherwise: `acc` becomes $s$ and `sat` becomes 0.
4. Else (`en` is 0): `acc` holds its value and `sat` becomes 0.

## Task 1 — Find the corner cases on paper (10 min) · P

Before writing any code, list the situations most likely to hide a bug. Think about boundaries, signs, priorities and the flag. Aim for at least six. Write them in `paper/` or in `answers.md`. Keep the list, because we will compare it against the hidden mutants at the end.

## Task 2 — Write the reference model (10 min) · N

Fill in `code/sat_acc_ref.py` from the spec. Keep it plain Python. Add a few quick `assert` checks or a small pytest file in `code/` for the cases you can work out by hand.

## Task 3 — Write the testbench (25 min) · R

Write Part 1 of `rtl/test_sat_acc.py`. The runner in Part 2 is given. Use what you learned in 0.1:

- a **random test** that compares every cycle with your model. Choose the probabilities so that the interesting cases actually happen (remember the 8-bit counter);
- one or more **directed tests** that hit each corner case from Task 1 on purpose.

When an assertion fails, the message should say which cycle failed and what the inputs were. You will thank yourself later.

## Task 4 — Run it against the design and the practice mutants (10 min)

```bash
pixi run pytest ch00-s02-testbench/ -v              # real design: must PASS
MUTANT=p1 pixi run pytest ch00-s02-testbench/ -v    # must FAIL
MUTANT=p2 pixi run pytest ch00-s02-testbench/ -v    # must FAIL
```

Try **not** to open the mutant files until both fail. Then open them and check that your testbench failed for the right reason.

## Task 5 — Push for the hidden mutants

Commit and push, then tell me in the thread. I'll run your testbench against the four hidden mutants and report which ones it caught.

---

## Done when

- [ ] The testbench passes on `sat_acc.sv`.
- [ ] It fails on both practice mutants.
- [ ] It catches all four hidden mutants (iterate if not).

## Reflect

1. Which corner case from your Task 1 list turned out to matter most?
2. Did your random test alone catch everything? If not, why not?
3. Why can't a testbench that passes on the real design, on its own, tell you it is a good testbench?
