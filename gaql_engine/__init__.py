"""Offline mini-GAQL engine over the course's synthetic CSVs. Read-only; stdlib only."""

from .engine import Result, run_file, run_query
from .errors import GaqlError

__all__ = ["run_query", "run_file", "Result", "GaqlError"]
