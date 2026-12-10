# Monte-Carlo comparison of the Kalman filter of Sec. 4 under EQUAL-variance (R=1) noise.
# Same model and recursion as kalman_filter.py; fixed random seed. Output: kf_montecarlo.txt
import numpy as np
rng = np.random.default_rng(2025)
A = np.array([[1, 0.1], [0, 1]]); C = np.array([[1.0, 0]]); Q = np.diag([0.01, 0.01])
N, M = 100, 1000
s3 = np.sqrt(3.0)
noise = {"Gaussian N(0,1)": lambda n: rng.standard_normal(n),
         "Uniform U[-sqrt3,sqrt3]": lambda n: rng.uniform(-s3, s3, n),
         "Laplace(0,1/sqrt2)": lambda n: rng.laplace(0, 1 / np.sqrt(2), n)}
R = 1.0
res = {k: ([], []) for k in noise}
for name, gen in noise.items():
    for m in range(M):
        x = np.zeros(2); xh = np.zeros(2); P = np.eye(2); v = gen(N); em = []; ee = []
        w = rng.multivariate_normal([0, 0], Q, N)
        for k in range(N):
            x = A @ x + w[k]; z = x[0] + v[k]
            xp = A @ xh; Pp = A @ P @ A.T + Q
            K = (Pp @ C.T / ((C @ Pp @ C.T)[0, 0] + R)).ravel()
            xh = xp + K * (z - xp[0]); P = (np.eye(2) - np.outer(K, C.ravel())) @ Pp
            em.append(z - x[0]); ee.append(xh[0] - x[0])
        res[name][0].append(np.sqrt(np.mean(np.square(em)))); res[name][1].append(np.sqrt(np.mean(np.square(ee))))
print(f"Monte Carlo, {M} runs x {N} steps, seed 2025, all noises variance 1, R=1")
for name, (m, e) in res.items():
    m, e = np.array(m), np.array(e)
    print(f"{name:26s} RMSE meas={m.mean():.3f}  RMSE est={e.mean():.3f}  (std over runs {e.std():.3f})")
