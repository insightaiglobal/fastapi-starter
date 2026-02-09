from __future__ import annotations
import re
from typing import Final, Pattern

WHITESPACE: Final[Pattern[str]] = re.compile(r"\s")

__all__ = ["WHITESPACE"]
