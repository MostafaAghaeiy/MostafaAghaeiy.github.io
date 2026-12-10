# Kinematic Design and Comparison of Cam Profiles

| | |
|---|---|
| **Course** | Machine Dynamics, Sharif University of Technology |
| **Term** | Spring 2025 |
| **Instructor** | Prof. Hassan Sayyaadi |
| **Author** | Mostafa Aghaei |
| **Tools** | MATLAB, Python (NumPy, Matplotlib), SolidWorks, LaTeX |

## Summary

Design of a disc cam (dwell 60° – rise 22 mm over 120° – dwell 60° – return 120°, 3200 rpm, 25 mm base circle) with three follower motion laws — uniform, parabolic and simple harmonic. The laws were formulated phase by phase, evaluated numerically, drawn by graphical construction (the uniform cam was also modelled in SolidWorks), and compared in terms of velocity, acceleration and acceleration jumps.

## Highlights

- Closed-form kinematics for all phases; peak follower velocity 3.52 / 7.04 / 5.53 m/s and peak acceleration — / 2253 / 2779 m/s² (uniform / parabolic / harmonic).
- Shock analysis: velocity jumps (uniform) vs. acceleration jumps (parabolic: 3 per stroke, harmonic: 2).
- Reproducible Python scripts (`code/`) for the kinematic diagrams and the graphical-construction radii.

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_MachineDynamics_CamProfiles.pdf`](Aghaei_MachineDynamics_CamProfiles.pdf) | Report, 18 pages (467 kB) |
| `figures/` | Key figures of the report (5 images) |
| [`code/`](code/) | Python scripts: kinematic diagrams and peak values (cam_kinematics.py), graphical-construction figures (construction_figs.py) and construction radii (construction_radii.py). (3 files) (10 kB) |
| [`code/cam_profiles.m`](code/cam_profiles.m) | MATLAB script for the follower kinematics. (6 kB) |
| [`models/Uniform_cam.SLDPRT`](models/Uniform_cam.SLDPRT) | SolidWorks part model of the uniform-motion cam. (91 kB) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
