"""Construction radii R = r_b + y for drawing the cams by the graphical method, r_b = 25 mm, L = 22 mm.
Steps: parabolic 15 deg (8 steps per 120 deg), harmonic and uniform 20 deg (6 steps).
run: python -X utf8 construction_radii.py  -> construction_radii.txt
"""
import os
import numpy as np

RB, L, B = 25.0, 22.0, 120.0
law = {
    'uniform': lambda f: L * f,
    'parabolic': lambda f: np.where(f <= 0.5, 2 * L * f**2, L * (1 - 2 * (1 - f)**2)),
    'harmonic': lambda f: L / 2 * (1 - np.cos(np.pi * f)),
}
out = ['Construction radii R = 25 + y [mm]; angle measured from the start of the rise (the return is the mirror image)', '']
for name, step in (('uniform', 20), ('parabolic', 15), ('harmonic', 20)):
    ang = np.arange(0, B + 1e-9, step)
    R = RB + law[name](ang / B)
    out.append(f'{name:9s} (step {step} deg): ' + '  '.join(f'{a:5.0f}\u00b0:{r:6.2f}' for a, r in zip(ang, R)))
txt = '\n'.join(out) + '\n'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'construction_radii.txt'), 'w', encoding='utf8').write(txt)
print(txt)
