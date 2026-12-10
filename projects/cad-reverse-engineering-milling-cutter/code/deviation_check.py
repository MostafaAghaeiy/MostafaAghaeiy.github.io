"""3D comparison: scan vertices vs final CAD solid (exported STL).
Run: python -X utf8 deviation_check.py [scan.obj] [cad.stl]   (scan: the Milling_Tool.obj mesh; CAD: exported STL of the final solid)
Method: rigid best-fit alignment (trimmed ICP, best of 24 axis permutations x in-plane starts, then inlier
refinement), exact closest point on the CAD triangle mesh (trimesh + rtree) for every scan vertex; sign from the
face normal of the closest triangle (positive = scan vertex outside the CAD solid).
Six pocket-edge features (insert and clamping hardware, which are not part of the cutter body) are excluded from the statistics by a
tight segmentation: connected clusters of scan vertices with large outward deviation + a small margin.
"""
import itertools
import os
import sys
import numpy as np
import trimesh
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

HERE = os.path.dirname(os.path.abspath(__file__))
# usage: python -X utf8 deviation_check.py [scan.obj] [cad.stl]
SCAN = sys.argv[1] if len(sys.argv) > 1 else "Milling_Tool.obj"   # triangle-mesh scan of the cutter (OBJ)
CAD = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "models", "Face_milling_cutter_body.STL")
OUT = os.path.join(HERE, "deviation_check.txt")
FIG = os.path.join(HERE, "figs")
os.makedirs(FIG, exist_ok=True)
log = []

# segmentation parameters of the excluded insert / clamping-hardware features
SEED = 0.5      # mm: outward deviation that seeds a cluster
LINK = 1.5      # mm: linking distance of the connected clusters
MIN_CL = 1000   # vertices: minimum cluster size (the six features have ~5000 each)
MARGIN = 0.5    # mm: margin around the cluster vertices
TOLS = (0.1, 0.2, 0.5)
LIM = 0.5       # colour-map half range


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    log.append(s)


def rotz(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def kabsch(A, B):
    ca, cb = A.mean(0), B.mean(0)
    H = (A - ca).T @ (B - cb)
    U, _, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, cb - R @ ca


def icp(src, tree, R, t, iters, trim=0.8):
    for _ in range(iters):
        X = src @ R.T + t
        d, i = tree.query(X)
        k = d <= np.quantile(d, trim)
        dR, dt = kabsch(X[k], tree.data[i[k]])
        R, t = dR @ R, dR @ t + dt
    X = src @ R.T + t
    d, _ = tree.query(X)
    return R, t, np.sqrt(np.mean(np.sort(d)[: int(0.8 * len(d))] ** 2))


cad = trimesh.load(CAD, process=False)
# Scan vertices are read from the OBJ 'v' records (one point per position). A generic mesh loader splits a vertex
# wherever the OBJ gives the same position different normal indices, which inflates the count.
with open(SCAN, encoding="utf-8", errors="ignore") as fh:
    lines = fh.read().splitlines()
V = np.array([[float(c) for c in l.split()[1:4]] for l in lines if l.startswith("v ")])
F = np.array([[int(t.split("/")[0]) - 1 for t in l.split()[1:4]] for l in lines if l.startswith("f ")])
n_split = len(trimesh.load(SCAN, process=False).vertices)
P("CAD :", len(cad.faces), "triangles, watertight =", cad.is_watertight, ", volume = %.1f mm^3, area = %.1f mm^2" % (cad.volume, cad.area))
P("Scan: %d vertices ('v' records of the OBJ), %d triangles; vertices not referenced by any triangle: %d" % (len(V), len(F), len(V) - len(np.unique(F))))
P("Scan: a generic mesh loader returns %d vertices (%d more): it splits vertices that share one position but carry different normal indices." % (n_split, n_split - len(V)))
P("CAD  bbox min", np.round(cad.bounds[0], 2), "max", np.round(cad.bounds[1], 2), "ext", np.round(np.ptp(cad.bounds, 0), 2))
P("Scan bbox min", np.round(V.min(0), 2), "max", np.round(V.max(0), 2), "ext", np.round(np.ptp(V, 0), 2))
cen_off = np.linalg.norm(cad.bounds.mean(0) - (V.min(0) + V.max(0)) / 2)
ext_ok = np.allclose(np.ptp(cad.bounds, 0), np.ptp(V, 0), atol=3.0)
P("Frame check: bbox-centre offset = %.2f mm; extents match order = %s" % (cen_off, ext_ok))

samp, _ = trimesh.sample.sample_surface(cad, 400000, seed=1)
tree = cKDTree(samp)
rng = np.random.default_rng(0)
sub = V[rng.choice(len(V), 6000, replace=False)]

if cen_off > 2.0 or not ext_ok:
    P("Frames clearly differ -> rigid best-fit (trimmed ICP, scan -> CAD frame)")
    best = None
    perms = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product([1, -1], repeat=3):
            M = np.zeros((3, 3))
            for r in range(3):
                M[r, p[r]] = s[r]
            if np.linalg.det(M) > 0:
                perms.append(M)
    for M in perms:
        for a in np.deg2rad(np.arange(0, 360, 20)):
            R0 = rotz(a) @ M
            X = sub @ R0.T
            t0 = cad.bounds.mean(0) - (X.min(0) + X.max(0)) / 2
            R, t, e = icp(sub, tree, R0, t0, 12)
            if best is None or e < best[0]:
                best = (e, R, t)
    e, R, t = best
    P("coarse best trimmed-RMS = %.3f mm" % e)
    R, t, e = icp(V[rng.choice(len(V), 40000, replace=False)], tree, R, t, 40)
    P("refined (40k pts) trimmed-RMS = %.4f mm" % e)
    # inlier refinement: re-fit using only vertices within 0.5 mm of the CAD (keeps the insert and clamping hardware out of the fit)
    Vin = V[tree.query(V @ R.T + t)[0] < 0.5]
    Vin = Vin[rng.choice(len(Vin), min(40000, len(Vin)), replace=False)]
    R, t, e = icp(Vin, tree, R, t, 30, trim=0.98)
    P("inlier refinement (vertices within 0.5 mm, %d pts) trimmed-RMS = %.4f mm" % (len(Vin), e))
else:
    R, t = np.eye(3), np.zeros(3)
ang = np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))
P("Rigid transform scan->CAD (X' = R X + t):")
P("R =\n" + np.array2string(R, precision=5, suppress_small=True))
P("t =", np.round(t, 4), " rotation angle = %.2f deg, det(R) = %.4f" % (ang, np.linalg.det(R)))
X = V @ R.T + t

# ---- exact point-to-surface distance
CACHE = os.path.join(HERE, "_dev_cache.npz")
if os.path.exists(CACHE) and np.load(CACHE)["X"].shape == X.shape and np.allclose(np.load(CACHE)["X"], X):
    sd = np.load(CACHE)["sd"]
else:
    q, dist0, tri = trimesh.proximity.closest_point(cad, X)
    nrm = cad.face_normals[tri]
    sgn = np.sign(np.einsum("ij,ij->i", X - q, nrm))
    sgn[sgn == 0] = 1
    sd = dist0 * sgn
    np.savez(CACHE, X=X, sd=sd)
dist = np.abs(sd)
N = len(X)
P("\nDistance method: EXACT closest point on the CAD triangle mesh for all %d scan vertices;" % N)
P("sign = side of the closest CAD triangle normal (positive = scan vertex outside the CAD solid, i.e. CAD undersized).")

# ---- segmentation of the six insert and clamping-hardware pocket-edge features
seed_idx = np.where(sd > SEED)[0]
pairs = cKDTree(X[seed_idx]).query_pairs(LINK, output_type="ndarray")
g = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(len(seed_idx),) * 2)
nc, cl = connected_components(g, directed=False)
sizes = np.bincount(cl)
big_cl = [c for c in np.argsort(-sizes) if sizes[c] >= MIN_CL]
P("\nSegmentation of insert/clamping-hardware features: seeds = vertices with signed deviation > +%.1f mm (%d), connected with %.1f mm linking -> %d clusters, %d with >= %d vertices" % (
    SEED, len(seed_idx), LINK, nc, len(big_cl), MIN_CL))
seeds = []
for c in big_cl:
    m = seed_idx[cl == c]
    seeds.append(m)
    c3 = X[m].mean(0)
    P("  cluster n=%5d  r=%.1f  theta=%.0f deg  z=%.1f  signed mean %+.2f  max %.2f mm" % (
        len(m), np.hypot(c3[0], c3[1]), (np.degrees(np.arctan2(c3[1], c3[0])) + 360) % 360, c3[2], sd[m].mean(), sd[m].max()))
small = np.setdiff1d(np.arange(len(seed_idx)), np.where(np.isin(cl, big_cl))[0])
P("  remaining seed vertices not in these clusters (kept in the statistics): %d" % len(small))
assert len(big_cl) == 6, "expected six insert/clamping-hardware features"
core = np.concatenate(seeds)
excl = cKDTree(X[core]).query(X, distance_upper_bound=MARGIN)[0] < np.inf
P("Excluded = vertices within %.1f mm of the cluster vertices: %d of %d (%.2f %%); cluster vertices alone %d (%.2f %%)" % (
    MARGIN, excl.sum(), N, 100 * excl.mean(), len(core), 100 * len(core) / N))
P("Largest signed deviation outside the excluded region: %+.2f mm (max |d| %.2f mm)" % (sd[~excl].max(), dist[~excl].max()))
mod = ~excl
nm = int(mod.sum())
P("Modelled surface = %d vertices (%.2f %%)" % (nm, 100 * nm / N))

# ---- regions
r = np.hypot(X[:, 0], X[:, 1])
th = (np.degrees(np.arctan2(X[:, 1], X[:, 0])) + 360) % 360
z = X[:, 2]
SEC0 = 16.0 - 30.0  # sector k spans [SEC0+60k, SEC0+60(k+1)) deg; the six features sit at 16+60k deg
sect = np.floor(((th - SEC0) % 360) / 60).astype(int)
hub = r < 30
regions = [("Whole modelled surface", mod), ("Hub ($r<30$ mm)", mod & hub)]
for k in range(6):
    regions.append(("Sector %d" % (k + 1), mod & ~hub & (sect == k)))
regions.append(("All sectors ($r\\geq30$ mm)", mod & ~hub))


def stats_row(nm_, m):
    s, d = sd[m], dist[m]
    P("  %-28s n=%6d  mean %+.3f  mean|d| %.3f  RMS %.3f  median|d| %.3f  p95|d| %.3f  max|d| %.2f | within +-0.1/0.2/0.5: %.1f / %.1f / %.1f %%" % (
        nm_.replace("$", "").replace("\\geq", ">="), m.sum(), s.mean(), d.mean(), np.sqrt((s ** 2).mean()), np.median(d), np.percentile(d, 95), d.max(),
        *(100 * (d <= tl).mean() for tl in TOLS)))


P("\nSTATISTICS of the signed distance scan->CAD on the MODELLED surface (mm):")
for nm_, m in regions:
    stats_row(nm_, m)
P("\nFor reference, ALL scan vertices without any exclusion:")
stats_row("All vertices", np.ones(N, bool))
P("Excluded vertices only:")
stats_row("Excluded", excl)
P("\nAxial split of the modelled surface (z in CAD frame): body z<29.3 / cutting end z>=29.3")
stats_row("modelled, z<29.3", mod & (z < 29.3))
stats_row("modelled, z>=29.3", mod & (z >= 29.3))
P("Sector robustness: boundaries shifted by +30 deg -> RMS per sector (r>=30, modelled):",
  ["%.3f" % np.sqrt((sd[mod & ~hub & (np.floor(((th - SEC0 - 30) % 360) / 60).astype(int) == k)] ** 2).mean()) for k in range(6)])
rem = mod & (dist > 0.5)
P("Modelled vertices with |d| > 0.5 mm: %d (%.2f %%); outside CAD %d, inside CAD %d" % (rem.sum(), 100 * rem.sum() / nm, (sd[rem] > 0).sum(), (sd[rem] < 0).sum()))
if rem.sum():
    ri = np.where(rem)[0]
    pr = cKDTree(X[ri]).query_pairs(LINK, output_type="ndarray")
    gg = coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(ri),) * 2)
    _, c2 = connected_components(gg, directed=False)
    for c in np.argsort(-np.bincount(c2))[:6]:
        m = ri[c2 == c]
        c3 = X[m].mean(0)
        P("  residual cluster n=%4d r=%.1f th=%.0f z=%.1f signed mean %+.2f max|d| %.2f" % (
            len(m), np.hypot(c3[0], c3[1]), (np.degrees(np.arctan2(c3[1], c3[0])) + 360) % 360, c3[2], sd[m].mean(), dist[m].max()))
# machine-readable table for the report
import json
tab = {}
for nm_, m in regions + [("All vertices", np.ones(N, bool)), ("Excluded", excl)]:
    s, d = sd[m], dist[m]
    tab[nm_] = dict(n=int(m.sum()), mean=float(s.mean()), meanabs=float(d.mean()), rms=float(np.sqrt((s ** 2).mean())), median=float(np.median(d)),
                    p95=float(np.percentile(d, 95)), max=float(d.max()), **{"t%.1f" % tl: float(100 * (d <= tl).mean()) for tl in TOLS})
json.dump(tab, open(os.path.join(HERE, "_stats.json"), "w"), indent=1)

# ---- figures
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.patches import Patch
from matplotlib import cm

cmap = plt.get_cmap("coolwarm")
rgba = cmap(Normalize(-LIM, LIM)(np.clip(sd, -LIM, LIM)))
GREY = np.array([0.62, 0.62, 0.62, 1.0])
BLACK = np.array([0.1, 0.1, 0.1, 1.0])
rgba[mod & (dist > LIM)] = GREY
rgba[excl] = BLACK
fig = plt.figure(figsize=(11, 5.6))
views = [("Along the cutter axis (from the cutting face)", 90, -90), ("Oblique", 25, -55)]
for i, (ttl, el, az) in enumerate(views):
    ax = fig.add_subplot(1, 2, i + 1, projection="3d")
    el_r, az_r = np.radians(el), np.radians(az)
    vdir = np.array([np.cos(el_r) * np.cos(az_r), np.cos(el_r) * np.sin(az_r), np.sin(el_r)])
    o = np.argsort(X @ vdir)
    ax.scatter(X[o, 0], X[o, 1], X[o, 2], c=rgba[o], s=0.6, linewidths=0, rasterized=True)
    ax.view_init(elev=el, azim=az)
    ax.set_box_aspect(np.ptp(X, 0))
    ax.set_axis_off()
    ax.set_title(ttl, fontsize=9)
sm = cm.ScalarMappable(norm=Normalize(-LIM, LIM), cmap=cmap)
cb = fig.colorbar(sm, ax=fig.axes, orientation="horizontal", shrink=0.45, pad=0.0, aspect=30)
cb.set_label("signed deviation scan - CAD (mm); positive = scan outside the CAD surface", fontsize=8)
fig.legend(handles=[Patch(color=GREY, label="|deviation| > 0.5 mm (out of range)"), Patch(color=BLACK, label="excluded: insert and clamping hardware (%.1f %% of vertices)" % (100 * excl.mean()))],
           loc="lower center", ncol=2, fontsize=8, frameon=False, bbox_to_anchor=(0.5, -0.04))
fig.savefig(os.path.join(FIG, "deviation_map.png"), dpi=200, bbox_inches="tight")
plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ax[0].hist(np.clip(sd[mod], -1, 1), bins=200, color="#3b6ea5")
ax[0].set_yscale("log")
ax[0].set_xlabel("signed deviation (mm), modelled surface, clipped at $\\pm$1 mm")
ax[0].set_ylabel("scan vertices")
for tol in (-0.5, -0.2, -0.1, 0.1, 0.2, 0.5):
    ax[0].axvline(tol, color="k", lw=0.6, ls="--")
for nm_, m, c in (("modelled surface", mod, "#3b6ea5"), ("hub", mod & hub, "#c0504d")):
    d = np.sort(dist[m])
    ax[1].plot(d, np.arange(1, len(d) + 1) / len(d), color=c, label=nm_)
ax[1].set_xlim(0, 1)
for tol in TOLS:
    ax[1].axvline(tol, color="k", lw=0.6, ls="--")
ax[1].set_xlabel("unsigned deviation (mm)")
ax[1].set_ylabel("cumulative share of vertices")
ax[1].legend(fontsize=8, loc="lower right")
ax[1].grid(alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "deviation_hist.png"), dpi=200)
plt.close(fig)

open(OUT, "w", encoding="utf-8").write("\n".join(log) + "\n")
if "--keep-cache" not in sys.argv:
    os.remove(CACHE)
