"""Cross-check the constants by integrated Green kernels and analytic test fields."""

import mpmath as mp
from gap import check, Q

mp.mp.dps = 50


def gains():
    M = mp.matrix([[-mp.mpf(".5"), mp.mpf(".5")], [2 * mp.pi, -1]])
    values, U = mp.eig(M)
    R = U**-1
    result = []
    for i in range(2):

        def kernel(t):
            return sum(
                abs(U[1, k] * R[k, i]) * mp.exp(-abs(values[k]) * t) for k in range(2)
            )

        result.append(mp.quad(kernel, [0, mp.inf]))
    print("integrated gains", mp.nstr(result, 17))
    assert result[0] < mp.mpf("2.4") and result[1] < mp.mpf(".65")


def cap():
    for L in (mp.mpf(".3"), mp.mpf("3.7")):

        def integral(f):
            return mp.quad(
                lambda x: f(2 * mp.sqrt(1 - x**2 / L**2) / (mp.pi * L), x), [-L, L]
            )

        mass = integral(lambda u, x: u)
        var = integral(lambda u, x: u * x * x)
        cube = integral(lambda u, x: u**3)
        assert abs(mass - 1) < mp.mpf("1e-42") and abs(
            var * cube - 3 / (4 * mp.pi**2)
        ) < mp.mpf("1e-42")
        print(
            "semicircle radius",
            float(L),
            "variance times cubic integral",
            float(var * cube),
        )


if __name__ == "__main__":
    gains()
    cap()
    for x in ("1/3", "0", "1"):
        try:
            check(Q(x))
        except ValueError as exc:
            print("rejected", x, str(exc))
        else:
            raise RuntimeError("negative control accepted")
