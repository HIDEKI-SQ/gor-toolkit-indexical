from __future__ import annotations

def compute_Q2(skeleton: dict, anchors: dict) -> float:
    """Placeholder: ratio of nodes that have anchors."""
    nodes = skeleton.get("nodes", [])
    with_anchor = 0
    anchored = set(a.get("position") for a in anchors.get("transition", [])) if anchors else set()
    for n in nodes:
        if n.get("id") in anchored:
            with_anchor += 1
    return with_anchor / len(nodes) if nodes else 1.0

def compute_Q4(skeleton: dict, anchors: dict) -> float:
    """Placeholder: inverse path length score (toy)."""
    T = [a for a in (anchors or {}).get("transition", [])]
    if not T:
        return 0.0
    return sum(1.0/(i+1) for i,_ in enumerate(T)) / len(T)
