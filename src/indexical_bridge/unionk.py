from __future__ import annotations

def compute_L_U(report_original: str, report_transformed: str) -> float:
    """Lightweight Jaccard similarity on whitespace tokens (placeholder)."""
    a = set(report_original.split())
    b = set(report_transformed.split())
    if not a and not b:
        return 1.0
    u = len(a.union(b))
    i = len(a.intersection(b))
    return i / u if u else 0.0
