Planner vs baselines on held-out test queries (end-to-end latency, planning included). Speed-up is relative to the tuned threshold rule.

| Dataset | Labels | Method | Recall@10 | Mean ms | p50 ms | p95 ms | Speed-up |
|---|---|---|---|---|---|---|---|
| SIFT1M | independent | Cost-model planner | 0.998 | 0.371 | 0.405 | 0.682 | 21.1 |
| SIFT1M | independent | Threshold rule | 1.000 | 7.837 | 3.350 | 24.478 | 1.0 |
| SIFT1M | independent | Best fixed config | 1.000 | 7.790 | 3.412 | 24.439 | 1.0 |
| SIFT1M | independent | Oracle (hindsight) | 1.000 | 0.155 | 0.130 | 0.368 | 50.5 |
| SIFT1M | correlated | Cost-model planner | 0.914 | 0.926 | 0.338 | 0.785 | 8.0 |
| SIFT1M | correlated | Threshold rule | 1.000 | 7.410 | 3.405 | 22.810 | 1.0 |
| SIFT1M | correlated | Best fixed config | 1.000 | 7.362 | 3.451 | 22.806 | 1.0 |
| SIFT1M | correlated | Oracle (hindsight) | 0.902 | 0.351 | 0.179 | 0.748 | 21.1 |
| GIST-500K | independent | Cost-model planner | 0.945 | 0.946 | 1.057 | 1.730 | 2.0 |
| GIST-500K | independent | Threshold rule | 0.986 | 1.851 | 1.326 | 5.354 | 1.0 |
| GIST-500K | independent | Best fixed config | 0.998 | 5.126 | 1.878 | 17.377 | 0.4 |
| GIST-500K | independent | Oracle (hindsight) | 0.960 | 0.504 | 0.442 | 1.294 | 3.7 |
| GIST-500K | correlated | Cost-model planner | 0.950 | 1.617 | 1.434 | 3.847 | 1.1 |
| GIST-500K | correlated | Threshold rule | 0.927 | 1.842 | 1.323 | 6.764 | 1.0 |
| GIST-500K | correlated | Best fixed config | 0.978 | 5.121 | 1.306 | 21.181 | 0.4 |
| GIST-500K | correlated | Oracle (hindsight) | 0.941 | 0.596 | 0.539 | 1.476 | 3.1 |
| GloVe-100 | independent | Cost-model planner | 0.959 | 0.547 | 0.580 | 1.055 | 1.4 |
| GloVe-100 | independent | Threshold rule | 0.970 | 0.751 | 0.577 | 1.952 | 1.0 |
| GloVe-100 | independent | Best fixed config | 1.000 | 7.180 | 3.199 | 22.601 | 0.1 |
| GloVe-100 | independent | Oracle (hindsight) | 0.958 | 0.233 | 0.152 | 0.589 | 3.2 |
| GloVe-100 | correlated | Cost-model planner | 0.959 | 0.655 | 0.651 | 1.322 | 1.0 |
| GloVe-100 | correlated | Threshold rule | 0.955 | 0.684 | 0.560 | 1.928 | 1.0 |
| GloVe-100 | correlated | Best fixed config | 1.000 | 7.238 | 3.362 | 22.715 | 0.1 |
| GloVe-100 | correlated | Oracle (hindsight) | 0.942 | 0.293 | 0.226 | 0.710 | 2.3 |
| Deep1M | independent | Cost-model planner | 0.980 | 0.193 | 0.204 | 0.349 | 2.2 |
| Deep1M | independent | Threshold rule | 0.998 | 0.416 | 0.349 | 0.992 | 1.0 |
| Deep1M | independent | Best fixed config | 1.000 | 6.196 | 2.751 | 19.287 | 0.1 |
| Deep1M | independent | Oracle (hindsight) | 0.979 | 0.096 | 0.090 | 0.186 | 4.3 |
| Deep1M | correlated | Cost-model planner | 0.927 | 0.243 | 0.220 | 0.557 | 1.7 |
| Deep1M | correlated | Threshold rule | 0.937 | 0.415 | 0.316 | 1.491 | 1.0 |
| Deep1M | correlated | Best fixed config | 1.000 | 6.371 | 2.982 | 19.836 | 0.1 |
| Deep1M | correlated | Oracle (hindsight) | 0.922 | 0.142 | 0.129 | 0.309 | 2.9 |
| YFCC | native | Cost-model planner | 0.962 | 0.168 | 0.153 | 0.379 | 1.0 |
| YFCC | native | Threshold rule | 0.960 | 0.161 | 0.139 | 0.446 | 1.0 |
| YFCC | native | Best fixed config | 1.000 | 1.516 | 0.154 | 8.783 | 0.1 |
| YFCC | native | Oracle (hindsight) | 0.950 | 0.111 | 0.111 | 0.249 | 1.5 |
