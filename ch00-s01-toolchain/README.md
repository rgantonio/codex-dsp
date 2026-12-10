# 0.1 — Toolchain setup

**Goal:** by the end of this session, one command builds a small counter in Verilator and checks it against a Python reference model. Every later RTL exercise uses this same flow.

**Time:** about 45 minutes. **Steps:** N, R. **Read:** nothing from the book today.

---

## The idea

Every RTL exercise in this course has three pieces. There is a **design** in SystemVerilog. There is a **reference model** in Python, which says what the design should do. And there is a **testbench**, which drives the design, asks the reference model for the right answer, and compares the two.

Today the design is a 4-bit counter, so the reference model is trivial. That is on purpose. The point of this session is the plumbing, not the counter. Once the plumbing works, every later session can focus on the DSP.

The plumbing has three tools. **pixi** installs everything into one environment that lives inside the repository, so the setup is the same on any machine. **Verilator** turns the SystemVerilog into a fast C++ simulator. **cocotb** lets you write the testbench in Python, and since cocotb 2.0 it also has a built-in runner that builds and launches the simulator from a normal pytest function. So there are no Makefiles.

## Task 1 — Install pixi (5 min)

On Linux or macOS:

```bash
curl -fsSL https://pixi.sh/install.sh | sh
```

Open a new terminal so your shell picks up the new `PATH`, then check:

```bash
pixi --version
```

## Task 2 — Create the environment (10 min)

From the root of `codex-dsp`:

```bash
pixi install
```

pixi reads `pixi.toml`, downloads Python, NumPy, Verilator, a C++ compiler and cocotb, and puts them all in a hidden `.pixi/` folder. It also writes `pixi.lock`. The lock file records the exact version of every package. **Commit `pixi.lock`.** It is what makes the setup replicable, because anyone who runs `pixi install` later gets exactly the same versions.

If pixi says your platform is not supported, add it and try again, for example:

```bash
pixi workspace platform add osx-arm64
pixi install
```

Check that the tools are there. `pixi run` runs a command inside the environment:

```bash
pixi run verilator --version          # expect Verilator 5.054
pixi run python -c "import cocotb; print(cocotb.__version__)"   # expect 2.1.0
```

## Task 3 — Read the three pieces (10 min)

Open the files in this order:

1. `rtl/counter.sv` is the design: a counter with a synchronous reset and an enable.
2. `code/counter_ref.py` is the reference model. It takes a list of reset and enable values and returns the count expected after each clock edge.
3. `rtl/test_counter.py` holds two things. Look for the two comment banners.
   - **Part 1, the testbench**, is the function marked `@cocotb.test()`. It runs *inside* the simulator. It starts a clock, then on each cycle it drives inputs on the falling edge, waits for the rising edge, waits for `ReadOnly` so all signals have settled, and compares the count with the reference model.
   - **Part 2, the runner**, is the plain function `test_counter()`. pytest finds it and calls it. It asks Verilator to build the design, then launches the simulation with Part 1 as the test.

Before you run anything, answer this in one sentence: why does the testbench drive inputs on the *falling* edge instead of the rising edge?

## Task 4 — Run it (5 min)

From the repository root:

```bash
pixi run pytest ch00-s01-toolchain/ -v
```

The first run compiles the simulator, so it takes a few seconds. You should see `1 passed`.

## Task 5 — Break it on purpose (10 min)

A test you have never seen fail is a test you cannot trust. So make it fail, twice.

1. In `counter.sv`, change the reset value from `'0` to `4'd1`. Run the test again. Read the failure message: which cycle failed, and what did it expect?
2. Undo that change. Now break the **reference model** instead: remove the `% (1 << width)` wrap-around. Run again. Which cycle fails now, and why that one?

Undo both changes and confirm the test passes again.

## Task 6 — Look at waveforms (optional, 5 min)

In `test_counter()`, add `waves=True` to both `runner.build(...)` and `runner.test(...)`. Run the test again. A file `rtl/dump.vcd` appears. Open it in a waveform viewer such as GTKWave or Surfer, and find a cycle where `rst` goes high.

---

## Done when

- [ ] `pixi run pytest ch00-s01-toolchain/` passes on your machine.
- [ ] `pixi.lock` is committed.
- [ ] You saw both deliberate failures in Task 5 and can explain each one.

## Reflect

1. In your own words, what is the difference between the testbench and the runner?
2. Why is it useful for the reference model to be plain Python, with no cocotb in it?
3. What would you need to change in `test_counter()` to test an 8-bit counter instead?

**Next session (0.2):** you write a testbench yourself, from a spec, and try to catch some planted bugs.
