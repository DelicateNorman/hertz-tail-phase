"""Check the implication in (16), NOT the supplied continuum bounds."""

from flint import arb, ctx

ctx.prec = 160


def gap(x, y, h, lower, upper):
    """Require W(x) >= lower, W(y+h) <= upper. Returns bound on L(x)-L(y)."""
    x, y, h, lower, upper = map(arb, (x, y, h, lower, upper))
    if not (x >= 0 and y >= 0 and h > 0 and h <= 1):
        raise ValueError("require nonnegative positions and a shift in (0,1]")
    p = arb(3) / 2
    extra = 2 * (18 / (h * h)).log() + 8 * p.log()
    return lower * p ** (-x) - (upper + extra) * p ** (-y)


if __name__ == "__main__":
    p = arb(3) / 2
    x, y = arb("90.25"), arb("90.75")
    a, b = arb("6.69627118092"), arb("6.69627118085")
    val = gap(x, y, "1e-13", a * p**x, b * p**y)
    assert val > arb("6.99e-11")
    assert gap(x, y, "1e-13", b * p**x, b * p**y) < 0
    assert gap(45, 46, "1e-13", a * p**45, b * p**46) < 0
    print("conditional gap", val)
    print(
        "equal normalized inputs and shorter test rejected; pulse bounds NOT verified"
    )
