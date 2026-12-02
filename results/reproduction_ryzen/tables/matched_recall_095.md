Methods tuned for recall@10 = 0.95 on validation, scored on identical test executions. 'Worst selectivity' is the lowest per-selectivity mean recall.

| Dataset | Labels | Method | Recall@10 | Worst selectivity | Mean ms | p50 ms | p95 ms |
|---|---|---|---|---|---|---|---|
| SIFT1M | both | Cost-model planner | 0.950 | 0.817 | 0.530 | 0.400 | 0.837 |
| SIFT1M | indep. | Cost-model planner | 0.998 | 0.995 | 0.431 | 0.457 | 0.853 |
| SIFT1M | corr. | Cost-model planner | 0.902 | 0.638 | 0.628 | 0.319 | 0.793 |
| SIFT1M | both | Planner (global sel. only) | 0.963 | 0.901 | 12.914 | 0.320 | 106.710 |
| SIFT1M | indep. | Planner (global sel. only) | 0.994 | 0.978 | 0.388 | 0.389 | 0.848 |
| SIFT1M | corr. | Planner (global sel. only) | 0.933 | 0.805 | 25.440 | 0.253 | 243.034 |
| SIFT1M | both | Earlier planner (cutoff) | 0.967 | 0.943 | 1.572 | 0.211 | 21.665 |
| SIFT1M | indep. | Earlier planner (cutoff) | 0.975 | 0.949 | 0.221 | 0.205 | 0.503 |
| SIFT1M | corr. | Earlier planner (cutoff) | 0.958 | 0.923 | 2.924 | 0.217 | 22.240 |
| SIFT1M | both | Threshold rule | 1.000 | 1.000 | 8.213 | 3.560 | 28.352 |
| SIFT1M | indep. | Threshold rule | 1.000 | 1.000 | 9.084 | 3.800 | 29.474 |
| SIFT1M | corr. | Threshold rule | 1.000 | 1.000 | 7.342 | 3.398 | 22.975 |
| SIFT1M | both | Best fixed config | 1.000 | 1.000 | 8.209 | 3.556 | 28.348 |
| SIFT1M | indep. | Best fixed config | 1.000 | 1.000 | 9.080 | 3.796 | 29.470 |
| SIFT1M | corr. | Best fixed config | 1.000 | 1.000 | 7.337 | 3.394 | 22.971 |
| SIFT1M | both | Oracle (hindsight) | 0.951 | 0.809 | 0.253 | 0.142 | 0.528 |
| SIFT1M | indep. | Oracle (hindsight) | 1.000 | 1.000 | 0.155 | 0.130 | 0.368 |
| SIFT1M | corr. | Oracle (hindsight) | 0.902 | 0.618 | 0.351 | 0.179 | 0.748 |
| GIST-500K | both | Cost-model planner | 0.943 | 0.854 | 1.240 | 1.070 | 3.107 |
| GIST-500K | indep. | Cost-model planner | 0.945 | 0.813 | 1.136 | 1.058 | 3.079 |
| GIST-500K | corr. | Cost-model planner | 0.940 | 0.884 | 1.344 | 1.091 | 3.303 |
| GIST-500K | both | Planner (global sel. only) | 0.951 | 0.830 | 3.753 | 1.262 | 3.789 |
| GIST-500K | indep. | Planner (global sel. only) | 0.953 | 0.813 | 1.337 | 1.407 | 3.096 |
| GIST-500K | corr. | Planner (global sel. only) | 0.948 | 0.847 | 6.169 | 1.253 | 27.143 |
| GIST-500K | both | Earlier planner (cutoff) | 0.968 | 0.956 | 1.820 | 0.925 | 5.153 |
| GIST-500K | indep. | Earlier planner (cutoff) | 0.979 | 0.968 | 1.463 | 0.850 | 5.061 |
| GIST-500K | corr. | Earlier planner (cutoff) | 0.956 | 0.933 | 2.176 | 1.021 | 6.796 |
| GIST-500K | both | Threshold rule | 0.956 | 0.897 | 1.827 | 1.281 | 5.602 |
| GIST-500K | indep. | Threshold rule | 0.985 | 0.968 | 2.004 | 1.508 | 5.176 |
| GIST-500K | corr. | Threshold rule | 0.927 | 0.827 | 1.651 | 1.190 | 6.320 |
| GIST-500K | both | Best fixed config | 0.988 | 0.977 | 4.802 | 1.197 | 17.892 |
| GIST-500K | indep. | Best fixed config | 0.998 | 0.993 | 4.909 | 1.786 | 16.496 |
| GIST-500K | corr. | Best fixed config | 0.978 | 0.960 | 4.696 | 1.197 | 19.765 |
| GIST-500K | both | Oracle (hindsight) | 0.950 | 0.868 | 0.550 | 0.481 | 1.355 |
| GIST-500K | indep. | Oracle (hindsight) | 0.960 | 0.886 | 0.504 | 0.442 | 1.294 |
| GIST-500K | corr. | Oracle (hindsight) | 0.941 | 0.850 | 0.596 | 0.539 | 1.476 |
| GloVe-100 | both | Cost-model planner | 0.954 | 0.903 | 0.540 | 0.571 | 1.114 |
| GloVe-100 | indep. | Cost-model planner | 0.959 | 0.912 | 0.541 | 0.571 | 1.070 |
| GloVe-100 | corr. | Cost-model planner | 0.949 | 0.882 | 0.539 | 0.573 | 1.167 |
| GloVe-100 | both | Planner (global sel. only) | 0.950 | 0.897 | 0.529 | 0.570 | 1.064 |
| GloVe-100 | indep. | Planner (global sel. only) | 0.959 | 0.912 | 0.541 | 0.571 | 1.070 |
| GloVe-100 | corr. | Planner (global sel. only) | 0.941 | 0.880 | 0.517 | 0.567 | 1.057 |
| GloVe-100 | both | Earlier planner (cutoff) | 0.973 | 0.957 | 0.957 | 0.671 | 2.471 |
| GloVe-100 | indep. | Earlier planner (cutoff) | 0.983 | 0.966 | 0.868 | 0.919 | 1.930 |
| GloVe-100 | corr. | Earlier planner (cutoff) | 0.962 | 0.947 | 1.047 | 0.657 | 2.842 |
| GloVe-100 | both | Threshold rule | 0.962 | 0.897 | 0.704 | 0.557 | 1.912 |
| GloVe-100 | indep. | Threshold rule | 0.970 | 0.912 | 0.729 | 0.554 | 1.913 |
| GloVe-100 | corr. | Threshold rule | 0.955 | 0.882 | 0.679 | 0.561 | 1.845 |
| GloVe-100 | both | Best fixed config | 1.000 | 1.000 | 7.271 | 3.254 | 22.812 |
| GloVe-100 | indep. | Best fixed config | 1.000 | 1.000 | 7.241 | 3.254 | 22.836 |
| GloVe-100 | corr. | Best fixed config | 1.000 | 1.000 | 7.300 | 3.239 | 22.806 |
| GloVe-100 | both | Oracle (hindsight) | 0.950 | 0.895 | 0.263 | 0.186 | 0.650 |
| GloVe-100 | indep. | Oracle (hindsight) | 0.958 | 0.912 | 0.233 | 0.152 | 0.589 |
| GloVe-100 | corr. | Oracle (hindsight) | 0.942 | 0.879 | 0.293 | 0.226 | 0.710 |
| Deep1M | both | Cost-model planner | 0.947 | 0.919 | 0.199 | 0.200 | 0.387 |
| Deep1M | indep. | Cost-model planner | 0.980 | 0.961 | 0.187 | 0.198 | 0.332 |
| Deep1M | corr. | Cost-model planner | 0.914 | 0.877 | 0.212 | 0.201 | 0.450 |
| Deep1M | both | Planner (global sel. only) | 0.941 | 0.865 | 0.751 | 0.188 | 0.640 |
| Deep1M | indep. | Planner (global sel. only) | 0.972 | 0.907 | 0.207 | 0.193 | 0.465 |
| Deep1M | corr. | Planner (global sel. only) | 0.910 | 0.748 | 1.295 | 0.180 | 7.821 |
| Deep1M | both | Earlier planner (cutoff) | 0.968 | 0.957 | 0.328 | 0.216 | 0.557 |
| Deep1M | indep. | Earlier planner (cutoff) | 0.982 | 0.961 | 0.193 | 0.209 | 0.332 |
| Deep1M | corr. | Earlier planner (cutoff) | 0.955 | 0.929 | 0.463 | 0.247 | 0.921 |
| Deep1M | both | Threshold rule | 0.967 | 0.919 | 0.395 | 0.336 | 1.051 |
| Deep1M | indep. | Threshold rule | 0.998 | 0.994 | 0.401 | 0.341 | 0.961 |
| Deep1M | corr. | Threshold rule | 0.937 | 0.845 | 0.390 | 0.314 | 1.451 |
| Deep1M | both | Best fixed config | 1.000 | 1.000 | 6.263 | 2.824 | 19.528 |
| Deep1M | indep. | Best fixed config | 1.000 | 1.000 | 6.312 | 2.864 | 19.645 |
| Deep1M | corr. | Best fixed config | 1.000 | 1.000 | 6.215 | 2.715 | 19.408 |
| Deep1M | both | Oracle (hindsight) | 0.951 | 0.914 | 0.119 | 0.106 | 0.272 |
| Deep1M | indep. | Oracle (hindsight) | 0.979 | 0.956 | 0.096 | 0.090 | 0.186 |
| Deep1M | corr. | Oracle (hindsight) | 0.922 | 0.873 | 0.142 | 0.129 | 0.309 |
| YFCC | both | Cost-model planner | 0.958 | 0.882 | 0.165 | 0.161 | 0.355 |
| YFCC | both | Planner (global sel. only) | 0.963 | 0.896 | 0.170 | 0.165 | 0.366 |
| YFCC | both | Earlier planner (cutoff) | 0.970 | 0.925 | 0.184 | 0.159 | 0.431 |
| YFCC | both | Threshold rule | 0.960 | 0.863 | 0.160 | 0.138 | 0.457 |
| YFCC | both | Best fixed config | 1.000 | 1.000 | 1.459 | 0.173 | 8.512 |
| YFCC | both | Oracle (hindsight) | 0.950 | 0.901 | 0.111 | 0.111 | 0.249 |
