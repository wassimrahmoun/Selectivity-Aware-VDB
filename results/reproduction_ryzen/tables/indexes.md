Index build time and memory (IVF nlist ≈ 4√N, HNSW M=32, efConstruction=200). IVF stores its own copy of the vectors in list order; the HNSW graph is stored in addition to the raw vectors.

| Dataset | Vectors | Raw vectors MiB | IVF build s | IVF MiB | Part. IVF extra MiB | HNSW build s | HNSW graph MiB |
|---|---|---|---|---|---|---|---|
| SIFT1M | 1M × 128 | 488 | 53.0 | 498 | 1.38 | 141.3 | 260 |
| GIST-500K | 0.5M × 960 | 1831 | 46.2 | 1842 | 0.69 | 378.0 | 130 |
| GloVe-100 | 1M × 100 | 381 | 50.4 | 391 | 1.38 | 173.0 | 260 |
| Deep1M | 1M × 96 | 366 | 49.4 | 375 | 1.38 | 103.2 | 260 |
| YFCC | 1M × 192 | 732 | 61.5 | 743 | – | 144.1 | 260 |
