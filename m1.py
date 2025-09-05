
import sys
import os
import pandas as pd
import numpy as np
from pathlib import Path

def _coerce_numeric(df, cols):
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

def _pick_columns(df):
    """
    Ensure we have columns named val1..val8.
    If not present, try to rename the first 8 columns.
    """
    expected = [f"val{i}" for i in range(1, 9)]
    if all(c in df.columns for c in expected):
        return df[expected].copy()

    # Otherwise, take the first 8 columns and rename them.
    subset = df.iloc[:, :8].copy()
    subset.columns = expected
    return subset

def _combine_words_to_ts(words4, endian="le"):
    """
    Combine 4 signed 16-bit words into a single unsigned 64-bit integer.
    - words4: np.ndarray shape (N,4) with int64 (can include negatives).
    - endian: "le" (low->high) or "be" (high->low) 16-bit word order.
    Returns np.ndarray[uint64].
    """
    w = words4.astype(np.int64)
    # Convert signed 16-bit to unsigned (two's complement) to preserve raw bits
    wu = (w & 0xFFFF).astype(np.uint64)

    if endian == "le":
        ts = (wu[:, 0]
              | (wu[:, 1] << 16)
              | (wu[:, 2] << 32)
              | (wu[:, 3] << 48))
    else:  # "be"
        ts = (wu[:, 3]
              | (wu[:, 2] << 16)
              | (wu[:, 1] << 32)
              | (wu[:, 0] << 48))
    return ts

def _monotonic_decreases(s):
    """Count how many times the series decreases at stamped points (lower is better)."""
    idx = np.where(~np.isnan(s))[0]
    if len(idx) <= 1:
        return 0
    diffs = np.diff(s[idx])
    return int((diffs < 0).sum())

def process(input_path):
    input_path = Path(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # Read TSV robustly
    try:
        df = pd.read_csv(input_path, sep="\t", engine="python", encoding="utf-8-sig")
    except Exception:
        # Fallback if there are odd separators/spaces
        df = pd.read_csv(input_path, sep=r"\s+", engine="python", encoding="utf-8-sig", on_bad_lines="skip")

    df = _pick_columns(df)

    # Coerce numerics
    df = _coerce_numeric(df, [f"val{i}" for i in range(1, 9)])

    # Identify rows that have a timestamp in the last 4 columns (any non-zero)
    last4 = ["val5", "val6", "val7", "val8"]
    has_stamp = (df[last4].fillna(0).abs().sum(axis=1) != 0)

    # Prepare the 4-word arrays (fill NaNs with 0 so they don't affect bit ops)
    words = df[last4].fillna(0).to_numpy(dtype=np.int64)

    # Build both little-endian and big-endian 64-bit candidates
    ts_le = _combine_words_to_ts(words, "le").astype(np.float64)  # to allow NaN
    ts_be = _combine_words_to_ts(words, "be").astype(np.float64)

    # Mask rows without a stamp
    ts_le[~has_stamp.to_numpy()] = np.nan
    ts_be[~has_stamp.to_numpy()] = np.nan

    # Choose the order with fewer decreases (more likely correct)
    dec_le = _monotonic_decreases(ts_le)
    dec_be = _monotonic_decreases(ts_be)
    chosen = "le" if (dec_le <= dec_be) else "be"
    ts_chosen = ts_le if chosen == "le" else ts_be

    # Interpolate linearly; fill both ends for convenience
    ts_interp = pd.Series(ts_chosen).interpolate(method="linear", limit_direction="both").to_numpy()

    # Attach to dataframe
    df["is_stamped"] = has_stamp
    df["timestamp"] = ts_chosen
    df["timestamp_interp"] = ts_interp

    # Save near the input file
    out_path = input_path.with_name(input_path.stem + "_with_time.csv")
    df.to_csv(out_path, index=False)

    # Summary
    n_rows = len(df)
    n_stamped = int(has_stamp.sum())
    print(f"✅ Processed: {input_path.name}")
    print(f"   Rows: {n_rows}, Stamped rows: {n_stamped}, Endian chosen: {chosen.upper()}")
    print(f"   Output saved: {out_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python interpolate_timestamps.py <path_to_tsv_or_csv>")
        sys.exit(1)
    process(sys.argv[1])
