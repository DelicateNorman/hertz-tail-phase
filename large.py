"""Sufficient test for separation of two phases in the large-power regime."""

from flint import arb, ctx

ctx.prec = 128


def check(p):
    p = arb(p)
    d = 2 / (p + 3)
    rate = -2 * (16 * d * d).log()
    assert rate > 0
    e = d + 8 * d * (-rate / 2).exp() * (1 / rate + 1 / rate**2)
    peak = ((p + 2) / 2).log() / (p - 1)
    a, b, h = arb(".45"), arb(".88"), arb(".01")
    lower = ((1 - e) / (1 - a)).log() - peak
    extra = ((2 / (h * (1 - 1 / p)) ** 2).log() + 2 * p.log() / (p - 1)) / (p - 1)
    upper = -(1 - b - h).log() + extra
    print("p, spread, peak", p, e, peak)
    print("scaled lower, upper", lower * p ** (b - a), upper)
    return lower * p ** (b - a) > upper


if __name__ == "__main__":
    assert check(48)
    assert not check(32)
    print("separation certified at 48; same test fails at 32")
