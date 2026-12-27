# EN 81-20 & ASME A17.1 Elevator Hoistway Lighting Engineering Reference

**Maintained by**: Leon Wan — Lead Lighting & Industrial Engineer, [INNOLUX LIMITED](https://innolux.uk/) (UK Co. No. 10112783)  
**Free Online `.IES` / `.LDT` 3D Hoistway Simulator**: **[https://vadolux.com/simulator/](https://vadolux.com/simulator/)** *(Shortcut: `https://simulation.vadolux.com`)*  
**Quick 8-Language BOM & EN 81-20 Calculator**: [https://vadolux.com/calculator/](https://vadolux.com/calculator/)  
**OEM Bulk Specifications**: [https://elevatorshaftlighting.com/](https://elevatorshaftlighting.com/)

---

## Scope & Engineering Disclaimer
This repository publishes open technical reference tables, calibrated `.ies` sample references, and an open photometric pre-check solver aligned with **EN 81-20:2020 (Clause 5.2.1.4)**, **NF EN 81-20 / NF C 15-100**, and **ASME A17.1 / CSA B44 (Section 2.2.5)**.

- EN 81-20 and ASME A17.1 are **installed lift illumination performance standards**, not standalone luminaire certifications.
- Our browser-local [Vadolux Open Photometric Hoistway Simulator](https://vadolux.com/simulator/) parses user-provided **IESNA LM-63 (`.ies`)** and **EULUMDAT (`.ldt`)** files entirely client-side (zero server upload) using 3D direct candela interpolation + energy-conserving 7-bounce cavity radiosity. For Notified Body, TÜV, CTQ, or OCA submittals, request a free 24–48h formal DIALux evo 3D report at [vadolux.com](https://vadolux.com/).

## 1. Empirical Mounting Position Benchmark (122 m High-Rise DIALux evo Calibration)
*Benchmark scope: Empty-shaft WP1 (`Z = 0.000 m`, no car occlusion), `2.37 m × 3.00 m × 121.89 m` concrete shaft, Ceiling `70%` / Walls `49%` / Floor `20%`, `MF = 0.80`, `122 m` continuous FlexiLED Pro (`10.0 W/m`, `849 lm/m`, 160°+ batwing optics).*

| Mounting Configuration | DIALux evo `Ē` | Open Solver `Ē` (Error) | DIALux evo `E_min` | Open Solver `E_min` (Error) | 4-Wall EN 81-20 Check (`≥20 lx`) |
|---|---|---|---|---|---|
| **Center of Narrow Wall (`Y = 0.021 m`)** | `89.1 lx` | **`95.1 lx` (`+6.8%`)** | `48.2 lx` | **`53.9 lx` (`+11.8%`)** | **PASS** (`21.0–37.1 lx`) |
| **Opposite Narrow Wall Center (`Y = 2.981 m`)** | `86.7 lx` | **`85.4 lx` (`-1.5%`)** | `47.8 lx` | **`43.2 lx` (`-9.7%`)** | **PASS** (`21.0–35.2 lx` on 3/4 walls) |
| **Corner 45° Diagonal (`X = 2.356, Y = 2.979 m`)** | `70.4 lx` | **`72.4 lx` (`+2.9%`)** | `38.7 lx` | **`38.5 lx` (`-0.6%`)** | **FAIL** (far wall `9.02 lx < 20 lx`) |

*Key engineering takeaway: Moving the exact same continuous LED strip from a 45° corner to the center of the narrow wall increases average illuminance by **+26.6%** and raises minimum illuminance by **+24.5%** while eliminating sub-20 lx vertical wall shadows.*  
*Mean average-illuminance deviation of our open solver vs. DIALux evo across all 3 benchmark cases: **3.7%** (`solver/benchmark_vs_dialux.py`).*

## 2. Calibrated `.IES` Sample Files (Direct Download)
- [INNOLUX-FlexiLED-Pro-1m-1200lm.ies](https://vadolux.com/photometry/INNOLUX-FlexiLED-Pro-1m-1200lm.ies) — `10.8 W/m`, `1,200 lm/m`, 160°+ wide batwing C90–C270 optics
- [INNOLUX-FlexiLED-Pro-1m-DIALux849lm.ies](https://vadolux.com/photometry/INNOLUX-FlexiLED-Pro-1m-DIALux849lm.ies) — `10.0 W/m`, `849 lm/m`, exact DIALux evo 122 m calibration file
- [INNOLUX-FlexiLED-Basic-1m-1007lm.ies](https://vadolux.com/photometry/INNOLUX-FlexiLED-Basic-1m-1007lm.ies) — `9.58 W/m`, `1,007 lm/m`, 120° symmetric distribution

## 3. International Hoistway Illumination Requirements
See [`standards/en81-20-asme-a17-1-matrix.csv`](./standards/en81-20-asme-a17-1-matrix.csv) for machine-readable thresholds (`EN 81-20:2020`, `DIN EN 81-20`, `NF EN 81-20 / NF C 15-100`, `ASME A17.1 / CSA B44`), including MRL top machinery `≥ 200 lux` (Clause 5.2.1.4.2) and EN 81-20 Note 2 sensor orientation.

## 4. Related INNOLUX Industrial Portals
- [INNOLUX LIMITED Corporate Hub (UK 10112783)](https://innolux.uk/)
- [Vadolux Online IES/LDT Hoistway Simulator](https://vadolux.com/simulator/) · [Quick BOM Calculator](https://vadolux.com/calculator/)
- [FlexiLED Direct-AC Elevator Shaft Lighting (OEM & Bulk)](https://elevatorshaftlighting.com/)
- [INNOLUX Multi-Brand Elevator Spare Parts (23-SKU FCL)](https://innoluxelevator.com/)
- [InnoSolux Modular Pole-Less Solar Street Lights](https://innosolux.com/)
- [Innolux Sourcing — UK-Governed China Industrial Procurement](https://innoluxsourcing.com/)

*License: MIT · Not affiliated with Innolux Corporation (Taiwan).*
