# Simulation and Controller Design for a DC Motor

| | |
|---|---|
| **Course** | Fundamentals of Electrical Engineering 2, Sharif University of Technology |
| **Term** | Spring 2026 |
| **Instructor** | Soheil Vafaei |
| **Team** | Mostafa Aghaei, Mohammad Mahdi Zeynali, Mohammad Amin Abedini |
| **Tools** | MATLAB, Simulink, PID tuning, LaTeX |

## Summary

A permanent-magnet DC (PMDC) motor was modelled from its electrical and mechanical equations, built as a closed speed-control loop in MATLAB Simulink and controlled with a PID controller tuned with the PID Tuner app (transfer-function based). Speed, armature current, electromagnetic torque and angular displacement were analysed for a 6 V armature-voltage step with a 0.01 N.m load-torque step.

## Highlights

- Block-diagram model with back-EMF feedback; Laplace-domain equations of the armature circuit and mechanical part.
- Speed settles at about 425 rad/s (= V_a/K_v) in about 0.2 s without sustained oscillation.
- Start-up current peak about 1.9 A, settling near 0.9 A; steady torque about 0.0126 N.m (peak about 0.027 N.m).

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_ElectricalEngineering2_DCMotorControl.pdf`](Aghaei_ElectricalEngineering2_DCMotorControl.pdf) | Report, 10 pages (368 kB) |
| `figures/` | Key figures of the report (4 images) |
| [`models/DC_motor_control.slx`](models/DC_motor_control.slx) | Simulink model of the DC motor and its PID controller (open in MATLAB/Simulink). (33 kB) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
