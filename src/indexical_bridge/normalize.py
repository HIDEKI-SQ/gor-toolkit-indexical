from __future__ import annotations
import unicodedata
from typing import Tuple, Dict

def normalize_preserving(text: str) -> Tuple[str, Dict]:
    """Reversible-ish normalization sketch: NFC + strip spaces metadata."""
    reverse = {}
    # record spaces
    leading = len(text) - len(text.lstrip(" "))
    trailing = len(text) - len(text.rstrip(" "))
    reverse["leading_spaces"] = leading
    reverse["trailing_spaces"] = trailing
    # Unicode NFC
    norm = unicodedata.normalize("NFC", text.strip(" "))
    reverse["unicode_form"] = "NFC"
    return norm, reverse
