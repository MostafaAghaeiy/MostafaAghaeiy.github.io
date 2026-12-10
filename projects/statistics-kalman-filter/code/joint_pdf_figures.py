# Redraw Figures 1-2 from the report's own normalised pdf p_XY = 1.5(1-|x|-|y|) on |x|+|y|<=1.
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
a = 1.5
x = np.linspace(-1, 1, 801); X, Y = np.meshgrid(x, x)
Z = np.where(np.abs(X) + np.abs(Y) <= 1, a * (1 - np.abs(X) - np.abs(Y)), np.nan)
fig, ax = plt.subplots(figsize=(6, 5.4), dpi=200)
cs = ax.contourf(X, Y, Z, levels=np.linspace(0, 1.5, 61), cmap="viridis", vmin=0, vmax=1.5)
cb = fig.colorbar(cs, ax=ax, ticks=np.arange(0, 1.51, 0.25)); cb.set_label(r"$p_{XY}(x,y)$")
ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_aspect("equal")
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("figs/Figure_11.png"); plt.close(fig)

xs = np.linspace(-1, 1, 2001)            # includes x = 0
px = a * (1 - np.abs(xs)) ** 2
print("p_X(0) =", px[1000], " max =", px.max(), " integral =", np.trapezoid(px, xs))
fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=200)
ax.plot(xs, px, lw=1.6, label="$p_X(x)$")
ax.set_xlim(-1, 1); ax.set_ylim(0, 1.6); ax.set_yticks(np.arange(0, 1.51, 0.25))
ax.set_xlabel("$x$"); ax.set_ylabel("$p_X(x)$"); ax.grid(alpha=0.3); ax.legend()
fig.tight_layout(); fig.savefig("figs/Figure_22.png"); plt.close(fig)
