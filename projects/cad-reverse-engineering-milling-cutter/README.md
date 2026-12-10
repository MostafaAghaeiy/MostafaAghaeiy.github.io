# Reverse Engineering of an Indexable Face-Milling Cutter Body

| | |
|---|---|
| **Course** | Reverse Engineering, Sharif University of Technology |
| **Term** | Term 8 (2026) |
| **Instructor** | Prof. Hamid Haghshenas Gorgani |
| **Author** | Mostafa Aghaei |
| **Tools** | Geomagic for SOLIDWORKS, SolidWorks |

## Summary

Reconstruction of a parametric surface and solid CAD model of an indexable face-milling cutter body from a course-provided scan (172,958 vertices, 345,912 triangles) using Geomagic for SOLIDWORKS and SolidWorks surface tools.

## Highlights

- Hybrid mesh-to-surface-to-solid workflow, 344 itemised features (86 3D sketches, 71 reference planes, 66 trims, 32 fillets).
- Six insert pockets produced with a circular pattern; final solid volume 136,961 mm³, surface area 23,403 mm².
- Design-intent model with ideal primitives (circles, cylinders, perpendicular axes, planes) and a circular pattern: one blade sector modelled from the point cloud, five pattern copies.
- 3D comparison against the scan (exact point-to-surface distance after rigid best-fit, 172,958 scan vertices); inserts and clamping hardware are not part of the cutter body and are excluded (six pocket-edge features, 20.2 % of vertices). Modelled surface: RMS 0.29 mm, median 0.12 mm, 67.5 % within ±0.2 mm, 92.6 % within ±0.5 mm; central hub: RMS 0.19 mm, 73.1 % within ±0.2 mm, 98.3 % within ±0.5 mm.

## Contents of this folder

| Path | Description |
|---|---|
| [`Aghaei_ReverseEngineering_FaceMillingCutter.pdf`](Aghaei_ReverseEngineering_FaceMillingCutter.pdf) | Report, 12 pages (2.5 MB) |
| `figures/` | Key figures of the report (9 images) |
| [`models/Face_milling_cutter_body.SLDPRT`](models/Face_milling_cutter_body.SLDPRT) | SolidWorks part model of the cutter body (solid and construction surfaces). (20.1 MB) |
| [`models/Face_milling_cutter_body.STL`](models/Face_milling_cutter_body.STL) | STL export of the final solid (GitHub shows it in a 3D viewer). (4.3 MB) |
| [`code/deviation_check.py`](code/deviation_check.py) | Python script for the 3D comparison of the scan with the CAD solid (distance statistics, deviation map and histogram). (14 kB) |

Part of the [engineering portfolio](../../README.md) of Mostafa Aghaei.
