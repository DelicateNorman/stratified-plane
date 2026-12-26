"""Independent Fourier-grid diagnostics for the fixed profiles, no PDE time stepping."""

import numpy as np
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt


def sample(n, a, b, L=12):
    t = (np.arange(n) - n // 2) * (2 * L / n)
    X, Y = np.meshgrid(t, t)
    psi = -(a * (Y**3 - 3 * Y) + b * X * (Y**5 - 10 * Y**3 + 15 * Y)) * np.exp(
        -0.5 * (X**2 + Y**2)
    )
    k = 2 * np.pi * np.fft.fftfreq(n, d=2 * L / n)
    kx, ky = np.meshgrid(k, k)

    def apply(p, m):
        return np.fft.ifft2(np.fft.fft2(p) * m).real

    def dot(p, q):
        return np.sum(p * q) * (2 * L / n) ** 2 / np.pi

    def dx(p):
        return apply(p, 1j * kx)

    def dy(p):
        return apply(p, 1j * ky)

    U = dy(psi)
    V = -dx(psi)
    inv = np.zeros_like(ky, dtype=complex)
    np.divide(1, 1j * ky, out=inv, where=ky != 0)
    H = apply(V, inv)

    def coeff(f):
        return apply(f, 1 + ky**2)

    p, q, h = map(coeff, (U, dx(U), H))
    gain = -dot(p, coeff(U * dx(U) + V * dy(U)))

    def direct(r):
        # derivative of half squared H^2 at physical t=0, nu=1,
        # scaled by r^(-3); the temperature starts at zero.
        result = 0.0
        for field in (U, r * V):
            lhs = apply(field, (1 + r * r * kx * kx + ky * ky) ** 2)
            rhs = apply(field, -kx * kx) - U * dx(field) - V * dy(field)
            result += dot(lhs, rhs)
        return result

    return np.array([dot(p, p), dot(q, q), dot(h, h), gain]), direct, (t, U, V)


def reference(a, b):
    return np.array(
        [
            105 * (1112 * a * a + 24849 * b * b) / 512,
            105 * (1112 * a * a + 74547 * b * b) / 1024,
            3 * (472 * a * a + 14595 * b * b) / 256,
            17920 * a * a * b / 243,
        ]
    )


def check():
    for a, b in ((8, 1), (2, -3), (1, 0), (0, 1), (64, 8)):
        ref = reference(a, b)
        for n in (96, 160, 256):
            v, rate, _ = sample(n, a, b)
            err = np.max(abs(v - ref) / np.maximum(1, abs(ref)))
            print("A=%d B=%d n=%d error=%.4g" % (a, b, n, err))
            if n > 96:
                assert err < 1e-8
    # finite-r check uses nu=kappa=1, scale 8
    print("scaled instantaneous rate / pi; limit", ref[3] - ref[1])
    for r in (1 / 2, 1 / 4, 1 / 8, 1 / 16, 1 / 32, 1 / 64):
        print("%8g  %.10f" % (r, rate(r)))
    assert abs(rate(0) - (ref[3] - ref[1])) < 1e-6
    print("slow projected surplus / pi", ref[3] - ref[1] - ref[2])
    assert ref[3] - ref[1] - ref[2] > 0


def plot():
    navy = "#193750"
    green = "#007867"
    rust = "#b8491d"
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.6))
    fig.subplots_adjust(left=0.075, right=0.963, top=0.74, bottom=0.16, wspace=0.3)
    t, U, V = sample(320, 8, 1)[2]
    fig.text(
        0.055,
        0.9,
        "A long horizontal packet with positive projected growth",
        weight="bold",
        size=15,
        color=navy,
    )
    fig.text(
        0.055,
        0.823,
        "Initial data and analytic coefficients    /    ν = κ = 1    /    no time stepping",
        size=11,
        color="#415b69",
    )
    z = max(abs(U.ravel()))
    ax[0].pcolormesh(
        t, t, U / z, vmin=-1, vmax=1, cmap="RdBu_r", shading="auto", rasterized=True
    )
    ax[0].set_xlim(-4, 4)
    ax[0].set_ylim(-4, 4)
    ax[0].set_title("Horizontal velocity: red +, blue −", fontsize=11, color=navy)
    ax[0].set_xlabel("Slow coordinate X")
    ax[0].set_ylabel("Height y")
    n, d, w, g = reference(8, 1)
    lam = np.linspace(0, 8, 241)
    vals = (lam * g - d - w) / n
    ax[1].axhline(0, color=navy, lw=0.9)
    ax[1].fill_between(lam, 0, vals, where=vals > 0, color=green, alpha=0.11)
    ax[1].fill_between(lam, 0, vals, where=vals <= 0, color=rust, alpha=0.11)
    ax[1].plot(lam, vals, color=navy, lw=2)
    for x, c in [((d + w) / g, rust), (8, green)]:
        y = (x * g - d - w) / n
        ax[1].scatter([x], [y], s=51, c=c, zorder=4)
        ax[1].annotate(
            "%.3f" % x,
            (x, y),
            xytext=(-33, 12),
            textcoords="offset points",
            color=c,
            weight="bold",
        )
    ax[1].set_title("Slow slope divided by squared norm", fontsize=11, color=navy)
    ax[1].set_xlim(0, 8.5)
    ax[1].set_ylim(-1, 1.36)
    ax[1].set_xlabel("Profile multiplier")
    ax[1].grid(axis="y", alpha=0.18)
    for a in ax:
        a.spines[["right", "top"]].set_visible(False)
        a.tick_params(colors=navy)
    fig.savefig("packet.png", dpi=190)


if __name__ == "__main__":
    check()
    plot()
