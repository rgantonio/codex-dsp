"""Reference model for the counter. The RTL must match this, cycle by cycle."""


def counter_ref(rst: list[int], en: list[int], width: int = 4) -> list[int]:
    """Return the expected count after each rising clock edge."""
    count, out = 0, []
    for r, e in zip(rst, en):
        if r:
            count = 0
        elif e:
            count = (count + 1) % (1 << width)  # wraps around, like the hardware
        out.append(count)
    return out
