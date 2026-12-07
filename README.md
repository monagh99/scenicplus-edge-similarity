# scenicplus-edge-similarity

Comparing enhancer-driven gene regulatory networks (eGRNs) inferred with
[SCENIC+](https://github.com/aertslab/scenicplus) across biological replicates
of mouse hippocampus single-cell multiome data (scRNA-seq + scATAC-seq),
under normal sleep (WT) and sleep deprivation (SD).

Part of my M.Sc. thesis in Quantitative and Computational Biosciences,
University of Padova (Calura Lab).

## Design

Six SCENIC+ runs, one per replicate:

| Condition | Replicates |
|---|---|
| WT (normal sleep) | REP1_WT, REP2_WT, REP3_WT |
| SD (sleep deprivation) | REP1_SD, REP2_SD, REP3_SD |

Each network is split into three edge layers, which are then compared
between replicates:

- **TF → Region** (from SCENIC+ cistromes)
- **Region → Gene** (`region_to_gene`)
- **TF → Gene** (`TF2G_adj`)

## Pipeline

| Step | Script | Output |
|---|---|---|
| 1. Extract edges | `scripts/01_extract_edges.py` | `results/<REP>_TF2R.csv`, `_R2G.csv`, `_TF2G.csv` |
| 2. Edge similarity (Jaccard, overlap coefficient, Otsuka–Ochiai) | *to be added* | |

## Usage

```bash
pip install -r requirements.txt

# one replicate
python scripts/01_extract_edges.py --replicate REP1_WT

# all six
python scripts/01_extract_edges.py --all --data-root /path/to/RESULTS
```

`--data-root` must contain `REP*_*/scenicplus/scplus_obj.pkl`.
Existing outputs are never overwritten unless `--overwrite` is given.

## Data

The SCENIC+ objects and the derived edge tables are not included
(unpublished data; see `.gitignore`).

## Author

Mona Ghasemi · [LinkedIn](https://www.linkedin.com/in/mona-ghasemi-43937b197)
