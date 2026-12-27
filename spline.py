"""Numerical diagnostic, not an enclosure of a continuum profile."""

import numpy as np
from scipy.special import roots_legendre, logsumexp
from scipy.interpolate import make_interp_spline, BSpline


def run(p=1.5, n=16, R=108, k=11, m=56):
    x = np.arange(-3 * n, R * n + 1) / n
    X = abs(x)[:, None]
    z = roots_legendre(m)
    t = (1 + z[0]) / 2
    w = z[1] / 2
    width = np.minimum(1, 95 * p ** (-X))
    U = np.hstack([X - 1 + width * t, X + t])
    # second wing suppressed beyond width<1
    W = np.hstack([w * width * width * t, w * (1 - t) * np.where(width < 1, 0.0, 1.0)])
    LW = np.log(np.maximum(W, 1e-300))
    mask = W == 0
    LW[mask] = -np.inf
    U[mask] = 0
    U = np.minimum(U, R)
    V = 3 * (p - 1) * x * x + 0.02 * (p ** abs(x) - 1)
    S0 = make_interp_spline(x, V, k=k)
    B = BSpline.design_matrix(U.ravel(), S0.t, k)
    for j in range(225):
        S = make_interp_spline(x, V, k=k)
        y = -logsumexp(LW - p * (B @ S.c).reshape(U.shape), axis=1)
        new = y - y[3 * n]
        err = np.max(np.abs(new - V) / (1 + abs(V)))
        V = new
        if j > R + 20 and err < 3e-14:
            break
    b = -y[3 * n] / (p - 1)
    A = (V[-n - 1 : -1] + b) * p ** (-x[-n - 1 : -1])
    print("p,n,j,u(0),error", p, n, j, np.exp(-b), err)
    print("phase", A.mean(), np.ptp(A), np.fft.fft(A)[1] / n)
    assert err < 8e-14
    assert np.min(np.diff(V[3 * n : 8 * n], n=2)) > 0
    return x, V + b


if __name__ == "__main__":
    for n in (12, 20, 32):
        run(n=n, k=11, m=48)
    run(n=24, R=108, k=13, m=64)
    run(n=24, R=45, k=13, m=64)
