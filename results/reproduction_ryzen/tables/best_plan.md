Fastest single plan reaching recall@10 ≥ 0.95, per selectivity (from the budget sweeps).

| Dataset | Labels | Selectivity | Fastest plan at recall ≥ 0.95 | Budget | p50 ms | Pre-filter p50 ms |
|---|---|---|---|---|---|---|
| Deep1M | independent | 50% | HNSW in-search | 32 | 0.199 | 19.287 |
| Deep1M | independent | 10% | Partitioned IVF in-search | 64 | 0.138 | 5.494 |
| Deep1M | independent | 1% | Partitioned IVF in-search | 256 | 0.154 | 0.370 |
| Deep1M | independent | 0.1% | Pre-filter (exact) | – | 0.034 | 0.034 |
| Deep1M | correlated | 50% | HNSW in-search | 64 | 0.709 | 18.944 |
| Deep1M | correlated | 10% | Partitioned IVF in-search | 1024 | 0.769 | 5.390 |
| Deep1M | correlated | 1% | Pre-filter (exact) | – | 0.387 | 0.387 |
| Deep1M | correlated | 0.1% | Pre-filter (exact) | – | 0.035 | 0.035 |
| GIST-500K | independent | 50% | HNSW in-search | 128 | 2.702 | 54.963 |
| GIST-500K | independent | 10% | Partitioned IVF in-search | 128 | 1.190 | 14.530 |
| GIST-500K | independent | 1% | Partitioned IVF in-search | 256 | 0.469 | 1.957 |
| GIST-500K | independent | 0.1% | Pre-filter (exact) | – | 0.052 | 0.052 |
| GIST-500K | correlated | 50% | HNSW in-search | 128 | 4.167 | 48.252 |
| GIST-500K | correlated | 10% | Partitioned IVF in-search | 512 | 4.380 | 12.088 |
| GIST-500K | correlated | 1% | Partitioned IVF in-search | 512 | 0.865 | 1.248 |
| GIST-500K | correlated | 0.1% | Pre-filter (exact) | – | 0.052 | 0.052 |
| GloVe-100 | independent | 50% | Partitioned IVF in-search | 512 | 1.777 | 21.696 |
| GloVe-100 | independent | 10% | Partitioned IVF in-search | 1024 | 1.084 | 6.677 |
| GloVe-100 | independent | 1% | Pre-filter (exact) | – | 0.427 | 0.427 |
| GloVe-100 | independent | 0.1% | Pre-filter (exact) | – | 0.042 | 0.042 |
| GloVe-100 | correlated | 50% | HNSW post-filter | 256 | 2.282 | 22.157 |
| GloVe-100 | correlated | 10% | Partitioned IVF in-search | 1024 | 1.180 | 6.744 |
| GloVe-100 | correlated | 1% | Pre-filter (exact) | – | 0.447 | 0.447 |
| GloVe-100 | correlated | 0.1% | Pre-filter (exact) | – | 0.042 | 0.042 |
| SIFT1M | independent | 50% | HNSW in-search | 32 | 0.255 | 27.885 |
| SIFT1M | independent | 10% | Partitioned IVF in-search | 128 | 0.261 | 7.274 |
| SIFT1M | independent | 1% | Partitioned IVF in-search | 256 | 0.193 | 0.654 |
| SIFT1M | independent | 0.1% | Pre-filter (exact) | – | 0.041 | 0.041 |
| SIFT1M | correlated | 50% | HNSW in-search | 64 | 0.388 | 22.215 |
| SIFT1M | correlated | 10% | Partitioned IVF in-search | 1024 | 0.867 | 6.434 |
| SIFT1M | correlated | 1% | Pre-filter (exact) | – | 0.481 | 0.481 |
| SIFT1M | correlated | 0.1% | Pre-filter (exact) | – | 0.044 | 0.044 |
| YFCC | native | 3.7% | IVF in-search | 64 | 0.360 | 4.487 |
| YFCC | native | 0.42% | IVF in-search | 256 | 0.291 | 0.527 |
| YFCC | native | 0.045% | Pre-filter (exact) | – | 0.064 | 0.064 |
| YFCC | native | 0.0016% | Pre-filter (exact) | – | 0.009 | 0.009 |
