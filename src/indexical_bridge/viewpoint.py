from __future__ import annotations
from typing import List, Dict

def lift_viewpoint(reports: List[str], CLs: List[Dict]) -> str:
    """Public-frame mapping (toy). Requires MAY.coordinate_system and SHOULD.location."""
    if not CLs:
        raise ValueError("CLs empty")
    coord_sys = (CLs[0].get("MAY", {}) or {}).get("coordinate_system")
    if not coord_sys:
        raise ValueError("Coordinate system not defined")
    out = []
    for i, (rep, cl) in enumerate(zip(reports, CLs)):
        loc = (cl.get("SHOULD", {}) or {}).get("location")
        if not loc:
            raise ValueError(f"Location missing for report {i}")
        sid = cl.get("MUST", {}).get("speaker_id", f"user_{i}")
        # trivial mapping placeholder
        rep2 = rep.replace("左側", "北側").replace("手前", "X軸-方向")
        out.append(f"[{sid}]: {rep2}")
    return "\n".join(out)
