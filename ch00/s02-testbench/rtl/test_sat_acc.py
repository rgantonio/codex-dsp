"""Your cocotb testbench for sat_acc.sv. Part 2 (the runner) is given; Part 1 is yours."""
import os
import sys
from pathlib import Path

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, ReadOnly, RisingEdge

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
from sat_acc_ref import sat_acc_ref  # noqa: E402, F401

DW, AW = 8, 12


# ---------- Part 1: the testbench (yours) ----------
# Write one or more @cocotb.test() functions here. See the testbench spec in README.md.
#
# Tips:
# - Read a signed output with `dut.acc.value.to_signed()`.
# - Drive a negative input as `dut.din.value = -5`; cocotb converts it for you.
# - Each @cocotb.test() starts from a fresh simulation, so each one must start its own clock.


# ---------- Part 2: the runner (given) ----------
def test_sat_acc():
    """Run against the real design, or a mutant with e.g. `MUTANT=p1 pixi run pytest ...`."""
    from cocotb_tools.runner import get_runner

    mutant = os.environ.get("MUTANT")
    src = HERE / "mutants" / f"sat_acc_{mutant}.sv" if mutant else HERE / "sat_acc.sv"

    runner = get_runner("verilator")
    runner.build(
        sources=[src],
        hdl_toplevel="sat_acc",
        parameters={"DW": DW, "AW": AW},
        build_dir=HERE / f"sim_build_{mutant or 'dut'}",
        always=True,
    )
    runner.test(hdl_toplevel="sat_acc", test_module="test_sat_acc", test_dir=HERE)
