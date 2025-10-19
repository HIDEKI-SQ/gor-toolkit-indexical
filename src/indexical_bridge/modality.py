from __future__ import annotations
from typing import Dict

def shift_modality(text: str, CL: Dict) -> str:
    """Simple, safe modality operations respecting MAY.person_mood_tense_policy."""
    policy = (CL.get("MAY", {}) or {}).get("person_mood_tense_policy", "")
    if not policy:
        return text
    out = text
    if "1st->3rd" in policy:
        # ultra-light example — real implementation would use a tokenizer
        out = out.replace("私は", "user_?は").replace("わたしは", "user_?は")
    if "present->past" in policy:
        out = out.replace("する", "した")
    if "kore->sore" in policy:
        out = out.replace("これ", "それ").replace("この", "その")
    return out
