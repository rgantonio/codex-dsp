# codex-dsp
This repository for learning and practicing DSP concepts. It follows pen-and-paper theory, a numpy code, and eventually an RTL implementation.

## Layout

Each chapter has its own folder (`ch00/`, `ch01/`, ...), and each session is a subfolder named `sMM-short-name/`, for example `ch00/s01-toolchain/`. Each session folder holds:

- `README.md`: goal, reading, tasks, and when you are done
- `paper/`: hand derivations
- `code/`: the NumPy reference model
- `rtl/`: SystemVerilog components and their cocotb testbenches

## Quick start

```bash
curl -fsSL https://pixi.sh/install.sh | sh   # install pixi once
pixi install                                  # create the environment
pixi run pytest ch00/s01-toolchain/ -v        # run one exercise's tests
```

The environment (Python, NumPy, Verilator, cocotb) is defined in `pixi.toml`. Start with `ch00/s01-toolchain/README.md`.
