from fractions import Fraction as F


def exp(x):
    t = F(1)
    S = t
    for k in range(1, 70):
        t = t * x / k
        S += t
    return S, S + t * x / 70 / (1 - x / 71)


def above(x, y):
    assert exp(F(x))[0] > y


def below(x, y):
    assert exp(F(x))[1] < y


d = F(2, 51)
below("3.6", 1 / (16 * d * d))
r = F("7.2")
assert d + 8 * d * (16 * d * d) * (1 / r + 1 / r**2) < F(".041")
above(F(".069") * 47, 25)
below(".55", F(".959") / F(".55"))
assert 48**43 > F("5.2") ** 100
above("2.21", F(100, 11))
above("10", 2 / (F(".01") * F(47, 48)) ** 2)
above("4", 48)
a = F("5.2") * (F(".55") - F(".069"))
b = F("2.21") + (10 + F(8, 47)) / 47
print("rational scaled lower, upper", a, b)
assert a > b
