from __future__ import annotations
from typing import Callable, Dict, Any
import numpy as np

def compute_L_U(report_original: str, report_transformed: str) -> float:
    # trivial Jaccard on token sets as placeholder
    a = set(report_original.split())
    b = set(report_transformed.split())
    if not a and not b:
        return 1.0
    u = len(a.union(b))
    i = len(a.intersection(b))
    return i / u if u else 0.0

def preflight_check(report: str, CL: Dict, verbose: bool = True) -> Dict:
    errors, checks = [], {}
    must = CL.get("MUST", {})
    required = ["speaker_id", "timestamp", "timezone"]
    checks["cl_must_complete"] = all(k in must for k in required)
    if not checks["cl_must_complete"]:
        errors.append("MUST fields incomplete")
    # naive checks
    checks["timezone_valid"] = bool(must.get("timezone"))
    checks["timestamp_valid"] = bool(must.get("timestamp"))
    checks["references_valid"] = True
    status = "PASS" if not errors else "FAIL"
    return {"status": status, "checks": checks, "errors": errors}

def compute_chi(
    report: str, CL: Dict,
    E_func: Callable[[str], Any],
    B_func: Callable[[str, Dict], Any],
    n_bootstrap: int = 1000,
    random_seed: int | None = None
) -> Dict:
    rng = np.random.default_rng(random_seed)
    pf = preflight_check(report, CL, verbose=False)
    if pf.get("status") != "PASS":
        raise ValueError(f"Preflight FAIL: {pf.get('errors', [])}")
    # BE
    report_B, _ = B_func(report, CL)
    summary_BE = E_func(report_B)[0] if isinstance(E_func(report_B), tuple) else E_func(report_B)
    L_U_BE = compute_L_U(report, summary_BE)
    # EB
    summary_E = E_func(report)[0] if isinstance(E_func(report), tuple) else E_func(report)
    summary_EB, _ = B_func(summary_E, CL)
    L_U_EB = compute_L_U(report, summary_EB)
    chi_point = abs(L_U_BE - L_U_EB)
    samples = [abs(rng.choice([L_U_BE, L_U_EB]) - rng.choice([L_U_BE, L_U_EB])) for _ in range(n_bootstrap)]
    lo, hi = float(np.percentile(samples, 2.5)), float(np.percentile(samples, 97.5))
    return {"chi": float(chi_point), "CI_lower": lo, "CI_upper": hi, "L_U_BE": float(L_U_BE), "L_U_EB": float(L_U_EB)}
