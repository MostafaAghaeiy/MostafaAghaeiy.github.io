"""Graphical constructions of the cam profiles (parabolic 15 deg steps, harmonic 20 deg steps) and an overlay of the three
pitch curves. Conventions: R = r_b + y, the rise starts at polar angle 0, counter-clockwise.
run: python -X utf8 construction_figs.py -> fig_construction_parabolic.pdf, fig_construction_harmonic.pdf, fig_profiles_overlay.pdf
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RB, L, B = 25.0, 22.0, 120.0


def y_of(theta, law):                      # theta: absolute cam angle [deg], 0..360 (dwell 0-60, rise 60-180, ...)
    t = np.asarray(theta, float); y = np.zeros_like(t)
    f_r = np.clip((t - 60) / B, 0, 1); f_d = np.clip((t - 240) / B, 0, 1)
    g = {'uniform': lambda f: f,
         'parabolic': lambda f: np.where(f <= 0.5, 2 * f**2, 1 - 2 * (1 - f)**2),
         'harmonic': lambda f: 0.5 * (1 - np.cos(np.pi * f))}[law]
    y = np.where(t < 60, 0, np.where(t <= 180, L * g(f_r), np.where(t < 240, L, L * (1 - g(f_d)))))
    return y


def polar_xy(theta, R):                   # x = R cos(theta-60), y = R sin(theta-60)
    a = np.radians(theta - 60)
    return R * np.cos(a), R * np.sin(a)


plt.rcParams.update({'font.family': 'serif', 'font.size': 9})
th = np.linspace(0, 360, 1441)
colors = {'uniform': '#1f4e9c', 'parabolic': '#c0392b', 'harmonic': '#2e8b57'}

for law, step in (('parabolic', 15), ('harmonic', 20)):
    fig, ax = plt.subplots(figsize=(5.6, 5.6))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(RB * np.cos(t), RB * np.sin(t), color='0.55', lw=0.8, ls='--')
    ax.plot(*polar_xy(th, RB + y_of(th, law)), color=colors[law], lw=2.0)
    for k, rel in enumerate(np.arange(0, B + 1e-9, step)):
        for start in (60, 240):           # rise rays and return rays
            tabs = start + rel
            R = RB + y_of(tabs, law)
            ex, ey = polar_xy(tabs, 52)
            ax.plot([0, ex], [0, ey], color='0.7', lw=0.5, ls='-.')
            px, py = polar_xy(tabs, R)
            ax.plot(px, py, 'o', color='black', ms=3)
            if start == 60 and 0 < rel:
                lx, ly = polar_xy(tabs, R + 4.5)
                ax.text(lx, ly, f'{R:.2f}', ha='center', va='center', fontsize=7.5)
    ax.plot(0, 0, '+', color='black', ms=8)
    ax.text(0, -9, r'base circle $r_b = 25$ mm', ha='center', fontsize=8, color='0.35')
    ax.set_aspect('equal'); ax.axis('off')
    ax.set_xlim(-55, 55); ax.set_ylim(-55, 55)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, f'fig_construction_{law}.pdf')); fig.savefig(os.path.join(HERE, f'fig_construction_{law}.png'), dpi=110)
    plt.close(fig)

fig, ax = plt.subplots(figsize=(5.0, 5.0))
for law in ('uniform', 'parabolic', 'harmonic'):
    ax.plot(*polar_xy(th, RB + y_of(th, law)), color=colors[law], lw=1.8, label=law.capitalize())
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(RB * np.cos(t), RB * np.sin(t), color='0.6', lw=0.8, ls='--', label='Base circle')
ax.plot(0, 0, '+', color='black', ms=8)
ax.set_aspect('equal'); ax.grid(alpha=0.3); ax.set_xlabel('X [mm]'); ax.set_ylabel('Y [mm]')
ax.legend(frameon=False, fontsize=8, loc='lower left')
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'fig_profiles_overlay.pdf')); fig.savefig(os.path.join(HERE, 'fig_profiles_overlay.png'), dpi=110)
print('ok')
