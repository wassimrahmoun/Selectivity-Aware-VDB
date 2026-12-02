# Selectivity-aware filtered vector search

COEN 6317 (Vector Databases) course project, Concordia University, Fall 2026.
Team: Wassim Rahmoun, Ramprasad Giriraj and Emem Esther Usoh.

A filtered vector query asks for the 10 vectors closest to a query among those whose attribute equals some value X. We compare three ways to run such a query on IVF and HNSW indexes:

- Pre-filter: find the vectors that pass the filter, then search them exactly.
- Post-filter: run an unfiltered ANN search, drop the results that fail the filter, and widen the search until enough results pass.
- In-search filter: check the filter while traversing the index.

On top of these we build an attribute-partitioned IVF and a cost-model planner that picks a plan for each query. We compare the planner with a selectivity-threshold rule, the single best fixed configuration, and a hindsight oracle.

## Layout

```
vdb/
  data/      dataset loaders, subsetting, synthetic attributes, ground truth
  index/     IVF, partitioned IVF, HNSW (FAISS build, own instrumented search)
  plans/     pre-filter, post-filter, in-search filter
  planner/   query features, cost model, threshold baseline
  eval/      metrics (recall@k, latency, distance counts), experiment runner
scripts/     dataset download and experiment and plotting scripts
configs/     experiment configs
tests/       unit tests
```

## Setup

You need Python 3.10 or newer. We used 3.12.

macOS or Linux:

```bash
python3.12 -m venv .venv        # or: uv venv --python 3.12 .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest                          # run the tests
```

Windows: the experiment scripts are bash scripts, so install [Git for Windows](https://git-scm.com/) (it comes with Git Bash) and Python 3.12 (`winget install Python.Python.3.12`). Then, in Git Bash:

```bash
cd /c/path/to/vector-db-coen6317
py -3.12 -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
pytest                          # run the tests
export PYTHON=.venv/Scripts/python.exe
```

Keep the last line: the scripts look for the interpreter at `.venv/bin/python`, but a Windows virtual environment keeps it at `.venv/Scripts/python.exe`. Run the `export` again in every new Git Bash window. WSL (Ubuntu) also works and follows the macOS/Linux steps; keep the repo inside the Linux home folder rather than under `/mnt/c`, since reading files through `/mnt/c` is slow and inflates latency.

## Datasets

SIFT, GIST, Deep and GloVe get synthetic labels; YFCC uses its native tags. The committed summary results cover all five dataset families. The vectors themselves go under `datasets/` and are not committed.

```bash
python scripts/prepare_dataset.py sift     # also: gist, glove, deep, yfcc
```

The script downloads the dataset and writes these files for each attribute scheme (`independent` and `correlated`):

| File | Contents |
|------|----------|
| `base.npy`, `queries.npy` | float32 vectors (angular datasets are L2-normalised) |
| `<scheme>/labels.npy` | one integer label per base vector |
| `<scheme>/workload.npz` | (query, label) pairs at 50%, 10%, 1%, 0.1% selectivity, split into validation (30%) / test (70%) by query |
| `<scheme>/gt.npz` | exact filtered top-100 ids and squared L2 distances (-1 = fewer eligible vectors than k) |

Labels 0 to 3 have exactly those selectivities, and the remaining vectors get filler labels of about 1% each. With `independent` labels, every vector gets its label at random. With `correlated` labels, each label covers one compact region of the vector space.

## Indexes

```bash
python scripts/build_indexes.py sift      # IVF (nlist ~ 4 sqrt N) and HNSW (M=32, efC=200)
python scripts/check_indexes.py sift      # our search vs FAISS: recall, latency, distance counts
```

FAISS builds the index structures (the k-means centroids and the HNSW graph). Every search, though, runs through our own Numba kernels in `vdb/index/kernels.py`. They count each distance computation, so all plans are measured the same way. The partitioned IVF takes a few seconds to derive from the regular IVF index for each label scheme, so we don't save it separately.

## Plans

All six plans share one interface, `plan.search(query, label, k, budget)`, defined in `vdb/plans/`:

| Plan | Strategy | Budget knob |
|------|----------|-------------|
| `prefilter` | look up matching ids, exact search over them | none |
| `ivf_post`, `hnsw_post` | unfiltered ANN for ~k/selectivity candidates, drop non-matching, double and retry if short | nprobe / ef |
| `ivf_in` | skip non-matching list entries before computing distances | nprobe |
| `ivfpart_in` | jump to the label's slice of each partitioned list | nprobe |
| `hnsw_in` | traverse any node, only matching nodes become results | ef |

## Reproducing the experiments

This command reruns every experiment and regenerates all figures and tables:

```bash
uv venv --python 3.12 .venv && uv pip install -r requirements.txt   # once
scripts/reproduce.sh                  # all five datasets at full size
scripts/reproduce.sh --quick          # smoke run: 20 val / 10 test queries per selectivity
scripts/reproduce.sh --dry-run        # list the steps without running them
```

For each dataset, the script:

1. downloads the data and writes the labels and ground truth;
2. builds the indexes;
3. sweeps every plan over its budgets, on validation queries (planner training) and test queries (oracle and matched-recall lookup);
4. runs the live planner evaluation.

It then rebuilds `results/figures/` and `results/tables/`. It skips any step whose output already exists (`--force` reruns it), writes logs to `logs/`, and records the software and hardware in `results/environment.txt`.

The results in `results/` come from an Apple M4 with 16 GB of memory. A second, independent run on an AMD Ryzen 7 5800H laptop (Windows, Git Bash) is in `results/reproduction_ryzen/`, including its per-query files. A full run needs about 10 GB of disk and takes several hours, most of it in the sweeps. Absolute latencies will differ on other machines, but the ranking of the methods should stay the same.

If you run `--quick` first, delete `results/raw/` before the full run. The script skips any step whose output already exists, so the small smoke-run sweeps would otherwise be reused as if they were the full ones. The downloaded data, labels, ground truth and indexes can stay.

### Running on Windows

Use Git Bash, with the virtual environment from the setup above:

```bash
cd /c/path/to/vector-db-coen6317
source .venv/Scripts/activate
export PYTHON=.venv/Scripts/python.exe

scripts/reproduce.sh --quick --datasets "sift"   # smoke run, a few minutes after the download
rm -rf results/raw                               # drop the smoke-run sweeps

scripts/reproduce.sh --datasets "sift"           # then one dataset at a time
scripts/reproduce.sh --datasets "deep"
scripts/reproduce.sh --datasets "glove"
scripts/reproduce.sh --datasets "yfcc"
scripts/reproduce.sh --datasets "gist"
```

Plain `scripts/reproduce.sh` runs all five datasets in one go. Leave the Git Bash window open until it finishes; closing it stops the run. If a step fails, the script prints the end of that step's log and stops, and running the same command again picks up from there.

Latency is measured one query at a time, so keep the laptop plugged in, on its best-performance power mode, with sleep turned off and other programs closed. If downloads or index builds crawl, Windows Defender scanning the large files under `datasets/` and `indexes/` is a likely cause; adding those two folders to its exclusions helps.

You can also run single steps by hand, for example:

```bash
python scripts/sweep_plans.py sift independent --per-selectivity 100 --split val
```

This writes one row per query to `results/raw/` and a summary per plan, budget and selectivity to `results/`.

### Planner

```bash
python scripts/evaluate_planner.py sift --target 0.95
```

The script trains the planner on the validation sweeps of every scheme, then runs it live on the held-out test queries alongside two baselines.

`planner` is the cost-model planner in `vdb/planner/lagrangian.py`. It uses two kinds of features: global selectivity, and local selectivity near the query, read from a 256-cell histogram. For each (plan, budget) pair it predicts expected recall with fractional logistic regression and log latency with ridge regression. It then picks the pair that minimises `latency - λ·recall`, which is the same rule the hindsight oracle uses. λ is the smallest value whose out-of-fold choices on the validation queries meet the recall target. The decision runs in Numba and takes about 8 µs. Two options change this behaviour. `--planner cutoff` switches to the earlier rule, which picks the fastest configuration whose predicted probability of high recall clears a per-selectivity cutoff. `--per-bucket` calibrates a separate λ for each selectivity level.

`threshold` pre-filters when selectivity is below θ and otherwise runs one fixed (plan, budget). θ and the fallback are tuned on the validation queries.

`fixed` is the single fastest (plan, budget) that meets the target on the validation queries.

`python scripts/matched_recall.py` tunes every method for recall targets from 0.85 to 0.99 and scores them all on the same test runs. This includes an ablation that uses global selectivity only and the earlier cutoff planner.

The planner targets mean recall over the whole workload. Some selectivity levels can fall below the target while the overall mean meets it, so don't read the target as a per-level guarantee.

### Figures and tables

```bash
python scripts/make_figures.py          # every dataset with results
```

The script writes figures to `results/figures/` as PDF and PNG, and tables to `results/tables/` as Markdown and LaTeX (booktabs):

- `recall_latency_<dataset>`: recall against median latency for every plan across its budget sweep, by selectivity and label scheme
- `planner_comparison`: recall and mean latency for the planner, the threshold rule, the best fixed configuration and the oracle
- `planner_choices_<dataset>`: share of test queries sent to each plan
- `tables/planner_results`, `tables/best_plan`, `tables/indexes`: the numbers behind the figures, plus index build time and memory

The PDFs embed TrueType fonts, as the ACM template requires.

The per-query files in `results/raw/` are not committed, so a fresh clone has only the summary CSVs. The script then works from the summaries: the recall-latency figures, the planner comparison and the best-plan table come out exactly as with the per-query files. Three outputs need the per-query files and are left as they are when those files are missing: `planner_choices_<dataset>`, the p50/p95 columns of `tables/planner_results`, and `tables/indexes`. The index table also reads build times from `indexes/` on the current machine, so it is only rebuilt for results produced on that machine.

To work on another results folder, pass `--results`, for example `python scripts/make_figures.py --results results/reproduction_ryzen`. Figures and tables are written inside that folder.

`scripts/report_tables.py` writes LaTeX tables and `\newcommand` number macros for the report into `report/generated/`, and copies the figure PDFs into `report/figures/`. It takes the same `--results` option, plus `--out` for the destination. Without per-query files, it writes p95 latency, planning overhead and index build times as `--`.

### Checking the committed results

```bash
python scripts/audit_results.py         # checks committed summaries; writes results/audit.md
```

The audit checks that every dataset and scheme has its summary files, that the numbers are in valid ranges, and which selectivity levels the live planner left below 0.95 recall. It reads only the committed CSV summaries. It does not rerun anything, so it cannot confirm the timings.
