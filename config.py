"""Shared paths and schema helpers for the sales forecasting project."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "dataset" / "sales_data.csv"
OUTPUT = ROOT / "output"
GRAPHS = ROOT / "graphs"
MODELS = ROOT / "models"


def ensure_directories():
    for path in (OUTPUT, GRAPHS, MODELS):
        path.mkdir(parents=True, exist_ok=True)


def find_column(data, candidates, required=True):
    """Find a column case-insensitively, allowing harmless whitespace."""
    normalized = {str(column).strip().casefold(): column for column in data.columns}
    for candidate in candidates:
        if candidate.casefold() in normalized:
            return normalized[candidate.casefold()]
    if required:
        raise ValueError(
            f"Could not find any of {candidates}. Available columns: {list(data.columns)}"
        )
    return None
