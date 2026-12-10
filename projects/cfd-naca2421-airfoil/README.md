# Aerodynamic Analysis of the NACA 2421 Airfoil

| | |
|---|---|
| **Course** | Fluid Mechanics II, Sharif University of Technology |
| **Term** | Spring 2025 |
| **Author** | Mostafa Aghaei |
| **Tools** | ANSYS Fluent (ANSYS meshing), LaTeX |

## Summary

CFD simulation of the flow around a NACA 2421 airfoil in ANSYS Fluent. Three structured meshes (32,072 / 140,620 / 262,006 elements) were compared at 12 degrees angle of attack and turbulent Re = 2.9e6; the medium mesh was selected and checked against published lift and drag data. The study then compares a low-Re case (Re = 1e4, k-omega, indicative) with the turbulent case and the flow fields (static and dynamic pressure, velocity, vorticity, streamlines, pressure coefficient) at 12 and 4 degrees.

## Highlights

- Mesh independence: medium vs fine mesh differ by 0.15 % in C_l and 0.37 % in C_d.
- Medium mesh at 12 degrees: C_l = 1.2647, C_d = 0.0268 (5.4 % / 11.7 % from the reference chart).
- 4 degrees: C_l = 0.6031, C_d = 0.0136; attached flow and a milder pressure gradient.

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_FluidMechanics2_NACA2421_CFD.pdf`](Aghaei_FluidMechanics2_NACA2421_CFD.pdf) | Report, 20 pages (5.9 MB) |
| `figures/` | Key figures of the report (5 images) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
