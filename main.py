from dataclasses import dataclass
from collections import deque
from pathlib import Path
from typing import List, Dict, Tuple
import re

QUANTUM = 4

@dataclass
class Process:
    name: str
    arrival: int
    burst: int
    priority: int
    order: int

def process_number(name: str) -> int:
    match = re.fullmatch(r"P(\d+)", name.strip(), flags=re.IGNORECASE)
    return int(match.group(1)) if match else 10**9
