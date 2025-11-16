"""
Very simple safety filter.

For now:
- We have a small list of unsafe / vulnerable words in English.
- If any appear in the transcript, we mark it as unsafe.

Later:
- We will extend this for Telugu and Hindi.
- We can plug in transformer-based classifiers.
"""

from typing import Tuple

UNSAFE_KEYWORDS_EN = [
    "kill", "suicide", "bomb", "attack", "murder",
    "hate", "terror", "hack", "destroy"
]

def safety_check(text: str, lang: str = "en") -> Tuple[bool, str]:
    """
    Returns:
        (is_safe, label)
    """
    lowered = (text or "").lower()

    for word in UNSAFE_KEYWORDS_EN:
        if word in lowered:
            return False, f"unsafe_keyword:{word}"

    return True, "safe"
