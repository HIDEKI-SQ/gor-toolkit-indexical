from __future__ import annotations

from typing import List, Dict, Tuple

def validate_cl_must(CL: Dict) -> bool:
    must = CL.get("MUST", {})
    required = ["speaker_id", "timestamp", "timezone"]
    return all(k in must for k in required)

def find_all(text: str, needle: str) -> List[int]:
    """Return codepoint-based start indices of all occurrences of `needle`."""
    idxs, start = [], 0
    while True:
        i = text.find(needle, start)
        if i < 0:
            break
        idxs.append(i)
        start = i + len(needle)
    return idxs

def replace_at(text: str, pos: int, replacement: str, length: int = None) -> str:
    """Replace a slice starting at `pos` with `replacement` (length = len of original if omitted)."""
    if length is None:
        # this is safe for fixed phrases like "私"/"今日"/"ここ" etc.
        length = 1
    return text[:pos] + replacement + text[pos+length:]

def format_timestamp(ts: str) -> str:
    # naive passthrough — callers supply ISO8601
    return ts.split("T")[0]

def bind_deixis(text: str, CL: Dict) -> Tuple[str, List[Dict]]:
    """
    Bind indexicals to Context Ledger values.
    Returns (text_bound, change_log)
    """
    if not validate_cl_must(CL):
        raise ValueError("CL.MUST fields incomplete")

    log: List[Dict] = []
    bound = text

    # People
    for ix in ["私", "わたし", "自分"]:
        for pos in find_all(bound, ix):
            bound = replace_at(bound, pos, CL["MUST"]["speaker_id"])
            log.append({"position": pos, "original": ix, "bound_to": CL["MUST"]["speaker_id"], "source": "CL.MUST.speaker_id"})

    # Time
    ts = format_timestamp(CL["MUST"]["timestamp"])
    for ix in ["今日", "本日", "今"]:
        for pos in find_all(bound, ix):
            bound = replace_at(bound, pos, ts)
            log.append({"position": pos, "original": ix, "bound_to": ts, "source": "CL.MUST.timestamp"})

    # Location (optional but recommended)
    loc = CL.get("SHOULD", {}).get("location")
    if loc:
        for ix in ["ここ", "この場所"]:
            for pos in find_all(bound, ix):
                bound = replace_at(bound, pos, loc, length=len(ix))
                log.append({"position": pos, "original": ix, "bound_to": loc, "source": "CL.SHOULD.location"})

    # Ref targets
    for ref in CL.get("MUST", {}).get("ref_targets", []):
        key = ref.get("type", "")
        rid = ref.get("id", "")
        phrase = f"この{key}"
        for pos in find_all(bound, phrase):
            bound = replace_at(bound, pos, rid, length=len(phrase))
            log.append({"position": pos, "original": phrase, "bound_to": rid, "source": f"CL.MUST.ref_targets[{rid}]"})

    return bound, log
