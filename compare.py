import numpy as np
from scipy.integrate import solve_ivp


def fourier(n, end, rate=0.1):
    v0 = np.zeros(n + 1)
    v0[0] = rate / 2
    k = np.arange(1, n + 1)

    def rhs(t, z):
        y = z[:-1]
        c = np.r_[y[::-1], 1, y]
        cube = np.convolve(np.convolve(c, c), c)[3 * n + 1]
        out = np.empty_like(z)
        out[:-1] = -k * k * y / 2 + k * z[-1] * (np.r_[1, y[:-1]] - np.r_[y[1:], 0]) / 2
        out[-1] = 2 * np.pi * cube / 3 - z[-1]
        return out

    return solve_ivp(
        rhs, (0, end), v0, method="BDF", atol=1e-12, rtol=1e-10, dense_output=True
    )


def grid(n, end):
    # Conservative coordinate-space flux at midpoints, periodic boundaries.
    dx = 2 * np.pi / n
    x = np.arange(n) * dx
    c, s = np.cos(x), np.sin(x + dx / 2)

    def rhs(t, z):
        y = z[:-1]
        nxt = np.roll(y, -1)
        flux = ((nxt - y) / dx + z[-1] * s * (y + nxt)) / 2
        out = np.empty_like(z)
        out[:-1] = (flux - np.roll(flux, 1)) / dx
        out[-1] = dx * np.sum(c * y**3) / 3 - z[-1]
        return out

    return solve_ivp(
        rhs,
        (0, end),
        np.r_[1 + 0.1 * c, 0],
        method="BDF",
        rtol=2e-9,
        atol=1e-11,
        dense_output=True,
    )


def verify():
    t = np.linspace(0, 3.3, 100)
    a, b = (fourier(n, t[-1]) for n in (40, 80))
    assert a.success and b.success
    print("Fourier change", np.max(abs(a.sol(t)[[0, -1]] - b.sol(t)[[0, -1]])))
    ref = b.sol(t)
    for n in (160, 320, 640):
        r = grid(n, t[-1])
        assert r.success
        y = r.sol(t)
        print(
            "grid",
            n,
            "memory and peak errors",
            np.max(abs(y[-1] - ref[-1])),
            np.max(abs(y[0] - 1 - 2 * np.sum(ref[:-1], axis=0))),
            "mass error",
            np.max(abs(np.mean(y[:-1], axis=0) - 1)),
        )
    z = ref[:, -1]
    print("t=3.3", z[0], z[-1], 1 + 2 * sum(z[:-1]))
    return b


if __name__ == "__main__":
    verify()
