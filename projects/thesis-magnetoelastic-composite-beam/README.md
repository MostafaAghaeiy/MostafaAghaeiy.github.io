# Finite Element Modelling of the Deformation of a Composite Beam Reinforced with Fibres Carrying Magneto-Elastic Particles
*Controlling Bending and Twisting with the Angle of Hard-Magnetic Fibres for Soft Actuators*

| | |
|---|---|
| **Type** | B.Sc. thesis |
| **Department** | Mechanical Engineering, Sharif University of Technology |
| **Supervisor** | Prof. Reza Naghdabadi |
| **Defense** | February 2027 |
| **Author** | Mostafa Aghaei |
| **Tools** | COMSOL Multiphysics (3D nonlinear FE), Python, LaTeX |

## Summary

Hard-magnetic soft materials (a rubbery matrix filled with permanently magnetised NdFeB particles) deform quickly and strongly in fields of a few tens of millitesla. In direct ink writing the particles of each filament are magnetised along the printing direction, so the filament angle is a fabrication parameter. This thesis models, with three-dimensional nonlinear finite elements in COMSOL, a soft beam reinforced with NdFeB-carrying fibres in a uniform field, and shows how the fibre angle selects the motion.

## Highlights

- In a uniform field the magnetic loading is exactly a dead tip force F cos(beta) plus a distributed twisting torque F sin(beta).
- Fibre angle selects the motion: at 20 mT, beta = 0 gives pure bending (77.7 deg) and beta = 90 deg pure twisting (71.9 deg); at large deflection bending and twisting couple, and fixed-axis (projected) angles underestimate the twist by up to 11.5 deg.
- Verified against beam theory (with effective stiffnesses) and validated against published bending experiments (tip-angle RMS error 4.1 deg).
- Clamped-clamped beams with axial fibres stay at rest, but with angled fibres they twist; a dimensionless design chart gives the fibre angle and field for a target bending/twist combination.
- An explicit-fibre model tests the homogenisation (one fibre layout): with a calibrated stiffness the homogenised model is within 1.51 % (cantilever) and 4.03 % (clamped-clamped twist); the rule of mixtures errs by up to 12.75 % in twist.

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_BScThesis_MagnetoelasticBeam.pdf`](Aghaei_BScThesis_MagnetoelasticBeam.pdf) | Full thesis, 105 pages (5.0 MB) |
| [`Aghaei_BScThesis_ExtendedAbstract.pdf`](Aghaei_BScThesis_ExtendedAbstract.pdf) | Extended abstract, 4 pages (175 kB) |
| `figures/` | Key figures of the report (4 images) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
