"""Reference model for the saturating accumulator. You write this one.

Follow the spec in README.md exactly. Keep it plain Python: no cocotb, no clock.
"""


def sat_acc_ref(
    rst: list[int], clr: list[int], en: list[int], din: list[int], dw: int = 8, aw: int = 12
) -> list[tuple[int, int]]:
    """Return the expected (acc, sat) after each rising clock edge.

    din holds signed integers in the range [-2**(dw-1), 2**(dw-1) - 1].
    acc is returned as a signed integer; sat is 0 or 1.
    """
    raise NotImplementedError("TODO: write the reference model")
