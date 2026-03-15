from __future__ import annotations

from pathlib import Path

import pandas as pd

from scnd_sphere.drives.schema import REQUIRED_COLUMNS


def load_replay_table(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path)
    elif path.suffix.lower() == ".parquet":
        df = pd.read_parquet(path)
    else:
        raise ValueError(f"Unsupported replay format: {path.suffix}")

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Replay file missing required columns: {missing}")

    df = df.sort_values("t_data", ascending=True).reset_index(drop=True)
    if df["t_data"].duplicated().any():
        raise ValueError("Replay file contains duplicated t_data rows.")
    return df
