"""Thick-walled sphere under internal pressure: closed-form (Lame) stresses and displacement.

Radial/tangential stress and radial displacement of a sphere with inner radius a, outer radius b and internal pressure P:
    A = P a^3 / (b^3 - a^3)
    sigma_r(r)     = A (1 - b^3 / r^3)
    sigma_theta(r) = A (1 + b^3 / (2 r^3))
    u(r)           = A / E [ (1 - 2 nu) r + (1 + nu) b^3 / (2 r^2) ]
Part 1: steel sphere (a = 0.5 m, P = 10 MPa) for six wall thicknesses.
Part 2: 5000 m^3 LPG Horton sphere (P = 1.7 MPa) - wall thickness for a 3.5 mm inner-displacement limit.
run: python -X utf8 thick_sphere_calcs.py
"""
import math

E, NU = 210e9, 0.3


def lame(r, a, b, P, E=E, nu=NU):
    A = P * a**3 / (b**3 - a**3)
    sigma_r = A * (1 - b**3 / r**3)
    sigma_t = A * (1 + b**3 / (2 * r**3))
    u = A / E * ((1 - 2 * nu) * r + (1 + nu) * b**3 / (2 * r**2))
    return sigma_r, sigma_t, u


print("== Part 1: a = 0.5 m, P = 10 MPa ==")
a, P = 0.5, 10e6
for t in (0.015, 0.028, 0.041, 0.054, 0.067, 0.080):
    b = a + t
    sr_a, st_a, u_a = lame(a, a, b, P)
    sr_b, st_b, u_b = lame(b, a, b, P)
    print(f"t = {t:.3f} m  sigma_r(a) = {sr_a / 1e6:7.3f} MPa  sigma_theta(a) = {st_a / 1e6:7.2f} MPa  "
          f"sigma_theta(b) = {st_b / 1e6:7.2f} MPa  von Mises(a) = {abs(sr_a - st_a) / 1e6:7.2f} MPa  "
          f"von Mises(b) = {abs(sr_b - st_b) / 1e6:7.2f} MPa  u(a) = {u_a * 1e3:7.4f} mm  u(b) = {u_b * 1e3:7.4f} mm")

print("\n== Part 2: Horton sphere, V = 5000 m^3, P = 1.7 MPa ==")
V, P, u_limit = 5000.0, 1.7e6, 3.5e-3
a = (3 * V / (4 * math.pi)) ** (1 / 3)
print(f"inner radius a = {a:.4f} m")
for t in (0.070, 0.075, 0.080):
    b = a + t
    sr_a, st_a, u_a = lame(a, a, b, P)
    _, st_b, _ = lame(b, a, b, P)
    print(f"t = {t * 1e3:5.1f} mm  sigma_theta(a) = {st_a / 1e6:6.2f} MPa  sigma_theta(b) = {st_b / 1e6:6.2f} MPa  u(a) = {u_a * 1e3:6.3f} mm")
t = 0.075
while lame(a, a, a + t, P)[2] > u_limit:
    t += 0.0001
st_a = lame(a, a, a + t, P)[1]
print(f"smallest wall with u(a) <= 3.5 mm: t = {t * 1e3:.1f} mm  (sigma_theta(a) = {st_a / 1e6:.1f} MPa)")
