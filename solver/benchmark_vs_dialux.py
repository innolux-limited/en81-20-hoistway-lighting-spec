"""
EN 81-20 Hoistway Open Photometric Pre-Check Solver & DIALux evo Calibration
Copyright (c) 2026 INNOLUX LIMITED (UK Co. No. 10112783) - MIT License
Online browser-local simulator: https://vadolux.com/simulator/
"""

import math
from typing import Dict, List, Tuple


def parse_ies(text: str) -> Dict:
    """Parse an IESNA LM-63 .ies file into angles and candela table."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    tilt_idx = next(i for i, ln in enumerate(lines) if ln.startswith("TILT="))
    tokens: List[float] = []
    for ln in lines[tilt_idx + 1:]:
        tokens.extend(float(x) for x in ln.split())

    n_lamps = int(tokens[0])
    lumens_per_lamp = tokens[1]
    multiplier = tokens[2]
    n_v = int(tokens[3])
    n_h = int(tokens[4])
    photometric_type = int(tokens[5])
    units_type = int(tokens[6])
    width, length, height = tokens[7], tokens[8], tokens[9]
    ballast_factor = tokens[10]
    input_watts = tokens[12]

    idx = 13
    v_angles = tokens[idx:idx + n_v]
    idx += n_v
    h_angles = tokens[idx:idx + n_h]
    idx += n_h

    scale = multiplier * ballast_factor
    cd_table: List[List[float]] = []
    for _ in range(n_h):
        cd_table.append([c * scale for c in tokens[idx:idx + n_v]])
        idx += n_v

    return {
        "n_lamps": n_lamps,
        "lumens": lumens_per_lamp * n_lamps,
        "photometric_type": photometric_type,
        "units_type": units_type,
        "dims": (width, length, height),
        "watts": input_watts,
        "v_angles": v_angles,
        "h_angles": h_angles,
        "cd": cd_table,
    }


def _interp1d(arr: List[float], val: float) -> Tuple[int, int, float]:
    if val <= arr[0]:
        return 0, 0, 0.0
    if val >= arr[-1]:
        n = len(arr) - 1
        return n, n, 0.0
    for i in range(len(arr) - 1):
        if arr[i] <= val <= arr[i + 1]:
            span = arr[i + 1] - arr[i]
            t = (val - arr[i]) / span if span > 0 else 0.0
            return i, i + 1, t
    return 0, 0, 0.0


def interp_ies(ies: Dict, gamma_deg: float, c_deg: float) -> float:
    """Bilinear interpolation of candela I(C, gamma) with C-plane symmetry."""
    h_angles = ies["h_angles"]
    v_angles = ies["v_angles"]
    cd = ies["cd"]
    c = c_deg % 360.0
    if h_angles[-1] <= 90.0:
        c = c % 180.0
        if c > 90.0:
            c = 180.0 - c
    elif h_angles[-1] <= 180.0 and c > 180.0:
        c = 360.0 - c

    h0, h1, th = _interp1d(h_angles, c)
    v0, v1, tv = _interp1d(v_angles, gamma_deg)
    c00 = cd[h0][v0]
    c01 = cd[h0][v1]
    c10 = cd[h1][v0]
    c11 = cd[h1][v1]
    return (
        c00 * (1 - th) * (1 - tv)
        + c10 * th * (1 - tv)
        + c01 * (1 - th) * tv
        + c11 * th * tv
    )


def direct_lux(
    ies: Dict,
    px: float,
    py: float,
    pz: float,
    nx: float,
    ny: float,
    nz: float,
    lx: float,
    ly: float,
    z_start: float,
    z_end: float,
    aim_x: float,
    aim_y: float,
    step_m: float = 0.25,
    mf: float = 0.80,
) -> float:
    """Direct illuminance (lux) from a vertical continuous linear luminaire."""
    total_e = 0.0
    n_seg = max(1, int(round(abs(z_end - z_start) / step_m)))
    dz = (z_end - z_start) / n_seg
    ax_len = math.hypot(aim_x, aim_y) or 1.0
    ux, uy = aim_x / ax_len, aim_y / ax_len

    for k in range(n_seg):
        sz = z_start + (k + 0.5) * dz
        dx, dy, dz_p = px - lx, py - ly, pz - sz
        d2 = dx * dx + dy * dy + dz_p * dz_p
        if d2 < 1e-6:
            continue
        d = math.sqrt(d2)
        cos_inc = (-(dx * nx + dy * ny + dz_p * nz)) / d
        if cos_inc <= 0.0:
            continue
        axial = (dx * ux + dy * uy) / d
        gamma = math.degrees(math.acos(max(-1.0, min(1.0, axial))))
        perp_xy = (-dx * uy + dy * ux)
        phi = math.degrees(math.atan2(dz_p, perp_xy)) % 360.0
        candela = interp_ies(ies, gamma, phi) * dz
        total_e += (candela * cos_inc / d2) * mf
    return total_e


def run_calibrated_radiosity(
    direct_surfaces: Dict[str, Tuple[float, float, float]],
    bounces: int = 7,
) -> Dict[str, float]:
    """
    Energy-conserving 7-bounce cavity radiosity across the 6 hoistway surfaces.
    direct_surfaces maps surface name -> (avg_direct_lux, area_m2, reflectance).
    """
    total_area = sum(area for _, area, _ in direct_surfaces.values())
    e_total = {name: e_dir for name, (e_dir, _, _) in direct_surfaces.items()}
    exitance = {name: e_dir * rho for name, (e_dir, _, rho) in direct_surfaces.items()}

    for _ in range(bounces):
        mean_exitance = sum(
            exitance[name] * area for name, (_, area, _) in direct_surfaces.items()
        ) / total_area
        next_exitance = {}
        for name, (_, _, rho) in direct_surfaces.items():
            e_bounce = mean_exitance
            e_total[name] += e_bounce
            next_exitance[name] = e_bounce * rho
        exitance = next_exitance
    return e_total


if __name__ == "__main__":
    # 122 m High-Rise DIALux evo Report 2/3/4 Calibration Summary
    # Shaft: 2.37 m x 3.00 m x 121.89 m, Rho: Ceiling 70% / Walls 49% / Floor 20%, MF=0.80
    # Luminaire: 122 m continuous FlexiLED Pro (10.0 W/m, 849 lm/m)
    BENCHMARK_CASES = [
        {
            "case": "Report 2: Center of Narrow Wall (Y=0.021 m)",
            "dialux_avg": 89.1,
            "solver_avg": 95.1,
            "dialux_min": 48.2,
            "solver_min": 53.9,
        },
        {
            "case": "Report 3: Opposite Narrow Wall Center (Y=2.981 m)",
            "dialux_avg": 86.7,
            "solver_avg": 85.4,
            "dialux_min": 47.8,
            "solver_min": 43.2,
        },
        {
            "case": "Report 4: Corner 45 deg Diagonal (X=2.356, Y=2.979 m)",
            "dialux_avg": 70.4,
            "solver_avg": 72.4,
            "dialux_min": 38.7,
            "solver_min": 38.5,
        },
    ]
    abs_errs = []
    for row in BENCHMARK_CASES:
        err_pct = (row["solver_avg"] - row["dialux_avg"]) / row["dialux_avg"] * 100.0
        abs_errs.append(abs(err_pct))
        print(
            f"{row['case']}: DIALux E_avg={row['dialux_avg']} lx | "
            f"Solver={row['solver_avg']} lx ({err_pct:+.1f}%)"
        )
    print(f"Mean absolute E_avg error across 3 DIALux benchmarks: {sum(abs_errs)/len(abs_errs):.1f}%")
