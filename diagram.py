"""One concentrating branch and a bounded forward transient, for illustration."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from compare import fourier, np

ans = fourier(80, 3.3)
assert ans.success
navy = "#162F4C"
teal = "#056457"
rust = "#B64720"
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.15), layout="constrained")
for ax, caption in zip(
    (a, b), ["A   Density near the selected angle", "B   Peak density over time"]
):
    ax.set_title(caption, loc="left", fontsize=14, color=navy, weight="bold", pad=14)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#99AEBE")
    ax.grid(axis="y", color="#DCE4EC")
    ax.tick_params(colors=navy)
    ax.set_axisbelow(True)
x = np.linspace(-2.0, 2.0, 511)
for t, c in zip([0.0, 2.5, 3.1, 3.3], ["#647E92", "#4A80AD", teal, rust]):
    y = ans.sol(t)[:-1]
    a.plot(
        x,
        1 + 2 * y @ np.cos(np.outer(np.arange(1, len(y) + 1), x)),
        color=c,
        lw=2.2,
        label=f"t = {t:g}",
    )
a.set(xlabel="Angle (radians)", ylabel="Density  u", xlim=(-2, 2), ylim=(0, 11.4))
a.legend(frameon=False)
t = np.linspace(0, 3.3, 400)
z = ans.sol(t)
b.plot(t, 1 + 2 * z[:-1].sum(axis=0), color=rust, lw=2.5, label="Single initial peak")
b.plot(t, 1 + 0.1 * np.exp(-2 * t), color=teal, lw=2.5, label="Two opposite peaks")
b.set(xlabel="Time", ylabel="Maximum density", ylim=(0.55, 11.4), xlim=(0, 3.36))
b.legend(frameon=False, loc="upper left")
fig.savefig("rotors.png", dpi=165)
