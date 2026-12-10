"""Cam-follower kinematics for the uniform, parabolic and simple-harmonic motion laws.

Disc cam with dwell 60 deg - rise 22 mm over 120 deg - dwell 60 deg - return over 120 deg, at 3200 rpm. The phase angle x and the
interval beta are used in radians when differentiating with respect to time (omega in rad/s).

Outputs (in this folder): fig_displacement, fig_velocity, fig_acceleration (pdf and png) and peaks.tex
run: python -X utf8 cam_kinematics.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
L = 22e-3                      # lift [m]
RB = 25e-3                     # base-circle radius [m]
BETA_DEG = 120.0               # rise and return interval [deg]
BETA = np.radians(BETA_DEG)    # [rad]
RPM = 3200.0
OMEGA = RPM * 2 * np.pi / 60   # [rad/s]
G = 9.80665


def kinematics(theta_deg, kind, beta=BETA, omega=OMEGA):
    """Return s [m], v [m/s], a [m/s^2] at absolute cam angle theta (deg)."""
    s = np.zeros_like(theta_deg); v = np.zeros_like(theta_deg); a = np.zeros_like(theta_deg)
    b = beta
    conv = np.pi / 180
    for i, t in enumerate(theta_deg):
        if t <= 60:
            continue
        if t <= 180:
            x = (t - 60) * conv
            if kind == 'uniform':
                s[i], v[i], a[i] = L / b * x, L / b * omega, 0.0
            elif kind == 'parabolic':
                if t <= 120:
                    s[i], v[i], a[i] = 2 * L / b**2 * x**2, 4 * L / b**2 * x * omega, 4 * L / b**2 * omega**2
                else:
                    s[i] = -2 * L / b**2 * x**2 + 4 * L / b * x - L
                    v[i] = (-4 * L / b**2 * x + 4 * L / b) * omega
                    a[i] = -4 * L / b**2 * omega**2
            else:
                s[i] = L / 2 * (1 - np.cos(np.pi * x / b))
                v[i] = L * np.pi / (2 * b) * np.sin(np.pi * x / b) * omega
                a[i] = L * np.pi**2 / (2 * b**2) * np.cos(np.pi * x / b) * omega**2
        elif t <= 240:
            s[i] = L
        else:
            x = (t - 240) * conv
            if kind == 'uniform':
                s[i], v[i], a[i] = L - L / b * x, -L / b * omega, 0.0
            elif kind == 'parabolic':
                if t <= 300:
                    s[i], v[i], a[i] = -2 * L / b**2 * x**2 + L, -4 * L / b**2 * x * omega, -4 * L / b**2 * omega**2
                else:
                    s[i] = 2 * L / b**2 * x**2 - 4 * L / b * x + 2 * L
                    v[i] = (4 * L / b**2 * x - 4 * L / b) * omega
                    a[i] = 4 * L / b**2 * omega**2
            else:
                s[i] = L / 2 * (1 + np.cos(np.pi * x / b))
                v[i] = -L * np.pi / (2 * b) * np.sin(np.pi * x / b) * omega
                a[i] = -L * np.pi**2 / (2 * b**2) * np.cos(np.pi * x / b) * omega**2
    return s, v, a


theta = np.linspace(0, 360, 7201)
kinds = ['uniform', 'parabolic', 'harmonic']
labels = {'uniform': 'Uniform', 'parabolic': 'Parabolic', 'harmonic': 'Harmonic'}
colors = {'uniform': '#1f4e9c', 'parabolic': '#c0392b', 'harmonic': '#2e8b57'}
res = {k: kinematics(theta, k) for k in kinds}

# --- figures ---
plt.rcParams.update({'font.family': 'serif', 'font.size': 10, 'axes.grid': True, 'grid.alpha': 0.35,
                     'figure.figsize': (6.4, 3.4), 'axes.spines.top': False, 'axes.spines.right': False})
specs = [('displacement', 0, 1e3, 'Follower displacement $y$ [mm]'),
         ('velocity', 1, 1.0, r'Follower velocity $\dot{y}$ [m/s]'),
         ('acceleration', 2, 1.0, r'Follower acceleration $\ddot{y}$ [m/s$^2$]')]
for name, idx, scale, ylab in specs:
    fig, ax = plt.subplots()
    for k in kinds:
        ax.plot(theta, res[k][idx] * scale, color=colors[k], lw=1.8, label=labels[k])
    for xv in (60, 180, 240):
        ax.axvline(xv, color='0.6', lw=0.6, ls=':')
    ax.set_xlim(0, 360); ax.set_xticks(range(0, 361, 60))
    ax.set_xlabel(r'Cam angle $\theta$ [deg]'); ax.set_ylabel(ylab)
    ax.legend(frameon=False, ncol=3, loc='upper center', bbox_to_anchor=(0.5, 1.13))
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, f'fig_{name}.pdf')); fig.savefig(os.path.join(HERE, f'fig_{name}.png'), dpi=160)
    plt.close(fig)

# --- peak values (closed form, cross-checked against the sampled arrays) ---
peaks = {
    'uniform': (L * OMEGA / BETA, 0.0),
    'parabolic': (2 * L * OMEGA / BETA, 4 * L * OMEGA**2 / BETA**2),
    'harmonic': (np.pi * L * OMEGA / (2 * BETA), np.pi**2 * L * OMEGA**2 / (2 * BETA**2)),
}
for k in kinds:
    vs, as_ = np.abs(res[k][1]).max(), np.abs(res[k][2]).max()
    assert abs(vs - peaks[k][0]) / peaks[k][0] < 1e-3, k
    if peaks[k][1]:
        assert abs(as_ - peaks[k][1]) / peaks[k][1] < 1e-3, k

rise_time = (BETA_DEG / 360) / (RPM / 60)
macros = {
    'PkOmega': f'{OMEGA:.1f}', 'PkBetaRad': f'{BETA:.4f}', 'PkRiseTimeMs': f'{rise_time * 1e3:.2f}',
    'PkVUni': f'{peaks["uniform"][0]:.2f}', 'PkVPar': f'{peaks["parabolic"][0]:.2f}', 'PkVHar': f'{peaks["harmonic"][0]:.2f}',
    'PkAPar': f'{peaks["parabolic"][1]:.0f}', 'PkAHar': f'{peaks["harmonic"][1]:.0f}',
    'PkAJumpPar': f'{2 * peaks["parabolic"][1]:.0f}',
    'PkAParG': f'{peaks["parabolic"][1] / G:.0f}', 'PkAHarG': f'{peaks["harmonic"][1] / G:.0f}',
    'PkMeanV': f'{L / rise_time:.2f}',
}
with open(os.path.join(HERE, 'peaks.tex'), 'w', encoding='utf8') as f:
    f.write('% generated by cam_kinematics.py — do not edit by hand\n')
    for k, v in macros.items():
        f.write(f'\\newcommand{{\\{k}}}{{{v}}}\n')

print(macros)
