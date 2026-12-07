"""Extract TF->Region, Region->Gene and TF->Gene edges from a SCENIC+ object.

Replaces the six per-replicate copies (01_extract_edges_REP*_*.py) with one
script, so every replicate is processed with identical code.

Usage
-----
    python scripts/01_extract_edges.py --replicate REP1_WT
    python scripts/01_extract_edges.py --all

Inputs : <data-root>/<REPLICATE>/scenicplus/scplus_obj.pkl
Outputs: <out-dir>/<REPLICATE>_TF2R.csv, _R2G.csv, _TF2G.csv
"""

import argparse
import pickle
from pathlib import Path

import pandas as pd

REPLICATES = ["REP1_WT", "REP2_WT", "REP3_WT", "REP1_SD", "REP2_SD", "REP3_SD"]


def load_scplus(path: Path):
    with open(path, "rb") as f:
        return pickle.load(f)


def tf2r_edges(scplus_obj) -> pd.DataFrame:
    """One row per (TF, Region) from the unfiltered cistromes."""
    cistromes = scplus_obj.uns["Cistromes"]["Unfiltered"]
    frames = []
    for key, pr in cistromes.items():
        df = pr.df
        region = (
            df["Chromosome"].astype(str)
            + ":" + df["Start"].astype(str)
            + "-" + df["End"].astype(str)
        )
        frames.append(pd.DataFrame({"TF": key.split("_(")[0], "Region": region}))
    return pd.concat(frames, ignore_index=True)


def write_csv(df: pd.DataFrame, path: Path, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        raise FileExistsError(f"{path} exists; use --overwrite to replace it")
    df.to_csv(path, index=False)
    print(f"  wrote {path} ({len(df):,} rows)")


def extract(replicate: str, data_root: Path, out_dir: Path, overwrite: bool) -> None:
    src = data_root / replicate / "scenicplus" / "scplus_obj.pkl"
    print(f"{replicate}: reading {src}")
    obj = load_scplus(src)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_csv(obj.uns["TF2G_adj"], out_dir / f"{replicate}_TF2G.csv", overwrite)
    write_csv(obj.uns["region_to_gene"], out_dir / f"{replicate}_R2G.csv", overwrite)
    write_csv(tf2r_edges(obj), out_dir / f"{replicate}_TF2R.csv", overwrite)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--replicate", choices=REPLICATES)
    g.add_argument("--all", action="store_true", help="process all six replicates")
    p.add_argument("--data-root", type=Path, default=Path("../.."),
                   help="folder containing REP*_*/scenicplus/ (default: ../..)")
    p.add_argument("--out-dir", type=Path, default=Path("results"))
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()

    for rep in (REPLICATES if a.all else [a.replicate]):
        extract(rep, a.data_root, a.out_dir, a.overwrite)


if __name__ == "__main__":
    main()
