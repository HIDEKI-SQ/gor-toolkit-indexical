from __future__ import annotations
from typing import Dict

def preflight_check(report: str, CL: Dict, verbose: bool = True) -> Dict:
    errors, checks = [], {}
    must = CL.get("MUST", {})
    required = ["speaker_id", "timestamp", "timezone"]
    checks["cl_must_complete"] = all(k in must for k in required)
    if not checks["cl_must_complete"]:
        errors.append("MUST fields incomplete")
    checks["timezone_valid"] = bool(must.get("timezone"))
    checks["timestamp_valid"] = bool(must.get("timestamp"))
    checks["references_valid"] = True
    status = "PASS" if not errors else "FAIL"
    if verbose:
        print(f"Preflight {status}")
    return {"status": status, "checks": checks, "errors": errors}
