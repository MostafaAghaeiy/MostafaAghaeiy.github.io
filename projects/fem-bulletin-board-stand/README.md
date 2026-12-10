# Static Stress and Resonance Analysis of a University Bulletin-Board Stand

| | |
|---|---|
| **Course** | Finite Element Method, Sharif University of Technology |
| **Term** | Winter 2026 |
| **Instructor** | Prof. Reza Naghdabadi |
| **Author** | Mostafa Aghaei |
| **Tools** | Abaqus, LaTeX |

## Summary

Abaqus model of a bulletin-board stand (3 mm panel, 6 mm columns, S4R shell elements, Tie-constrained welds, fixed base) under wind loads of 5, 12, 20 and 28 m/s. For each speed the static von Mises stress and displacement, and a steady-state dynamic response around the vortex-shedding frequency (12.5-70 Hz), were computed after a modal analysis. A column-thickness study (3-6 mm) is included.

## Highlights

- Static maximum stress 1.97 / 11.4 / 30.9 / 54.7 MPa at 5 / 12 / 20 / 28 m/s; maximum displacement 25.0 mm at 28 m/s.
- Dynamic responses at the excitation frequencies are smaller than the static ones; no resonance peak in the sweeps of Cases 2-4; Case 1 (5 m/s) is the closest to resonance (sweep maximum at 11.6 Hz vs 12.5 Hz excitation).
- Column thickness 3 -> 5 mm lowers the maximum stress from 79.2 to 54.2 MPa; 6 mm gives 54.7 MPa.

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_FiniteElement_BoardStand.pdf`](Aghaei_FiniteElement_BoardStand.pdf) | Report, 16 pages (5.1 MB) |
| `figures/` | Key figures of the report (5 images) |
| [`models/Board_stand.SLDPRT`](models/Board_stand.SLDPRT) | SolidWorks part model of the bulletin-board stand. (86 kB) |
| [`models/abaqus_inputs/`](models/abaqus_inputs/) | Abaqus input decks: case1–case4 (wind loads of 5, 12, 20 and 28 m/s) and opt1–opt3 (variants for the column-thickness study). (7 files) (2.3 MB) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
