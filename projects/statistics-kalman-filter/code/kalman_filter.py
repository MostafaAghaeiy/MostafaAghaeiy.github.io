# Re-run of KF.m with the standard Kalman recursion (prior from the previous ESTIMATE, P carried forward).
# Same model, noise models and plot layout as KF.m. Output: figs/matlab1.png .. matlab3.png + RMSE table.
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(2025)
A = np.array([[1, 0.1], [0, 1]]); C = np.array([[1, 0]]); Q = np.diag([0.01, 0.01])
N = 100
cases = [("Gaussian", 1.0, lambda: rng.standard_normal()),
         ("Uniform", 1 / 3, lambda: (rng.random() - 0.5) * 2),
         ("Non-Gaussian", 0.5, lambda: 0.5 * rng.laplace(0.0, 1.0))]

x = np.zeros(2); truth = np.zeros((N, 2)); meas = {c[0]: np.zeros(N) for c in cases}
est = {c[0]: np.zeros(N) for c in cases}
xh = {c[0]: np.zeros(2) for c in cases}; P = {c[0]: np.eye(2) for c in cases}
for k in range(N):
    x = A @ x + rng.multivariate_normal([0, 0], Q)
    truth[k] = x
    for name, R, noise in cases:
        z = (C @ x)[0] + noise()
        meas[name][k] = z
        xp = A @ xh[name]; Pp = A @ P[name] @ A.T + Q
        K = Pp @ C.T / ((C @ Pp @ C.T)[0, 0] + R)
        xh[name] = xp + (K * (z - (C @ xp)[0])).ravel()
        P[name] = (np.eye(2) - K @ C) @ Pp
        est[name][k] = xh[name][0]

for i, (name, R, _) in enumerate(cases, 1):
    fig, ax = plt.subplots(figsize=(7.0, 4.6), dpi=150)
    t = np.arange(1, N + 1)
    ax.plot(t, truth[:, 0], "b", lw=1.2, label="True State")
    ax.plot(t, meas[name], "r.", ms=4, label=f"Measurements ({name})")
    ax.plot(t, est[name], "g", lw=1.2, label=f"Estimated State ({name})")
    ax.set_title(f"Kalman Filter with {name} Measurement Noise")
    ax.set_xlabel("Time step"); ax.set_ylabel("Position"); ax.grid(alpha=0.3); ax.legend(loc="best", fontsize=8)
    fig.tight_layout(); fig.savefig(f"figs/matlab{i}.png"); plt.close(fig)
    e_m = np.sqrt(np.mean((meas[name] - truth[:, 0]) ** 2))
    e_e = np.sqrt(np.mean((est[name] - truth[:, 0]) ** 2))
    big = np.argmax(np.abs(meas[name] - truth[:, 0])) + 1
    print(f"{name:13s} R={R:.3f}  RMSE meas={e_m:.2f}  RMSE est={e_e:.2f}  max|meas err|={np.max(np.abs(meas[name]-truth[:,0])):.2f} at k={big}")
