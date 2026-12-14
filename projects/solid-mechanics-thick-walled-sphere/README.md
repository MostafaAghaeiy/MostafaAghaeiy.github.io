# Effect of Wall Thickness on the Stress Distribution and Deformation of a Thick-Walled Sphere under Internal Pressure

| | |
|---|---|
| **Course** | Strength of Materials, Sharif University of Technology |
| **Term** | Spring 2025 |
| **Instructor** | Prof. Reza Naghdabadi |
| **Author** | Mostafa Aghaei |
| **Tools** | MATLAB, LaTeX |

## Summary

Closed-form solution for a thick-walled spherical shell under internal pressure, derived from equilibrium, strain--displacement relations and Hooke's law with two pressure boundary conditions. The solution is validated against the boundary conditions and evaluated for a steel sphere (a = 0.5 m, P = 10 MPa, E = 210 GPa, nu = 0.3) with six wall thicknesses from 15 to 80 mm, and for a 5000 m^3 LPG Horton sphere at 1.7 MPa.

## Highlights

- The tangential stress governs and peaks at the inner surface: von Mises stress falls from 176.8 MPa (t = 15 mm) to 41.7 MPa (t = 80 mm).
- Stress, strain and displacement plots across the wall for six thicknesses, plus von Mises contour plots.
- Horton sphere: the 3.5 mm inner-displacement limit governs and gives a design wall of about 92 mm (tangential stress about 98 MPa, below the stress limit).

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_StrengthOfMaterials_ThickSphere.pdf`](Aghaei_StrengthOfMaterials_ThickSphere.pdf) | Report, 11 pages (842 kB) |
| `figures/` | Key figures of the report (3 images) |
| [`code/`](code/) | Python scripts: closed-form stresses and wall-thickness design (thick_sphere_calcs.py) and the displacement plot (displacement_plot.py). (2 files) (3 kB) |
| [`code/`](code/) | MATLAB scripts for the stress and strain fields and the von Mises contour plots. (2 files) (4 kB) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
