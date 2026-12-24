"""Put the Worker's src/ on the path, so `pytest sandbox/worker/tests` runs from the repo root."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
