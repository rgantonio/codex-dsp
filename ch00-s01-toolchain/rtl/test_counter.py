"""cocotb testbench for counter.sv, plus a pytest entry point that builds and runs it."""
import random
import sys
from pathlib import Path

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, ReadOnly, RisingEdge

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
from counter_ref import counter_ref  # noqa: E402

WIDTH = 4


# ---------- Part 1: the testbench (runs inside the simulator) ----------
@cocotb.test()
async def counter_matches_reference(dut):
    """Drive random reset/enable and compare every cycle with the reference model."""
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

    n = 200
    rst = [1] + [int(random.random() < 0.05) for _ in range(n - 1)]  # reset first, then rarely
    en = [int(random.random() < 0.7) for _ in range(n)]
    expected = counter_ref(rst, en, WIDTH)

    for cycle in range(n):
        await FallingEdge(dut.clk)  # drive inputs away from the active edge
        dut.rst.value = rst[cycle]
        dut.en.value = en[cycle]
        await RisingEdge(dut.clk)
        await ReadOnly()  # wait until all signals settle, then read
        got = int(dut.count.value)
        assert got == expected[cycle], f"cycle {cycle}: got {got}, expected {expected[cycle]}"


# ---------- Part 2: the runner (pytest calls this; it builds and launches the simulator) ----------
def test_counter():
    from cocotb_tools.runner import get_runner

    runner = get_runner("verilator")
    runner.build(
        sources=[HERE / "counter.sv"],
        hdl_toplevel="counter",
        parameters={"WIDTH": WIDTH},
        build_dir=HERE / "sim_build",
        always=True,
    )
    runner.test(hdl_toplevel="counter", test_module="test_counter", test_dir=HERE)
