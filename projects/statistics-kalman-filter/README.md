# Joint Densities, Transformations of Random Variables and Kalman Filtering

| | |
|---|---|
| **Course** | Probability and Statistics, Sharif University of Technology |
| **Term** | Fall 2024 |
| **Author** | Mostafa Aghaei |
| **Tools** | Python (SciPy), MATLAB, LaTeX |

## Summary

Mini-project: normalization, marginal, mean and covariance of a joint density on a diamond (a = 3/2, uncorrelated but dependent); densities of U = X + Y and Z = X + Y + V; two theory questions (Gaussian linear transformations, sums of dependent uniforms); Kalman-filter simulation with Gaussian, uniform and Laplace measurement noise.

## Highlights

- p_X(x) = 1.5(1 - |x|)^2; E[X] = 0, Cov(X, Y) = 0, X and Y dependent.
- p_U triangular on [-1, 2] (max 2/3); p_Z piecewise linear/quadratic on [-1, 3] (max 5/9).
- U = X + Y and V = X - Y are independent iff Var X = Var Y.
- Kalman filter roughly halves the position error (RMS 0.99 -> 0.53 for Gaussian noise, 0.80 -> 0.39 for Laplace noise).

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_ProbabilityStatistics_MiniProject.pdf`](Aghaei_ProbabilityStatistics_MiniProject.pdf) | Report, 16 pages (520 kB) |
| `figures/` | Key figures of the report (4 images) |
| [`code/`](code/) | Python scripts: joint-density questions (Q1.py, Q2.py), the figures (joint_pdf_figures.py), the Kalman filter (kalman_filter.py) and a Monte-Carlo comparison (kalman_montecarlo.py); run with Python 3, NumPy and Matplotlib. (5 files) (11 kB) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
