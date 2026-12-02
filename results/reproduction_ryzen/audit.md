# Committed-result audit

This checks the committed CSV summaries; it does not reproduce timing measurements or validate raw vectors.

## Coverage

| Dataset | Label schemes | Sweep summary rows | Live planner rows |
|---|---|---:|---:|
| sift | independent, correlated | 768 | 24 |
| gist | independent, correlated | 768 | 24 |
| glove | independent, correlated | 768 | 24 |
| deep | independent, correlated | 768 | 24 |
| yfcc | native | 296 | 12 |

## Checks

Structural errors: 0.

## Recall below 0.95 in live planner subgroups

The project calibrates mean recall across the whole workload. These subgroup values must not be described as a per-group guarantee.

| Dataset | Scheme | Selectivity | Recall@10 |
|---|---|---:|---:|
| sift | correlated | 0.5 | 0.688 |
| gist | correlated | 0.1 | 0.908 |
| gist | correlated | 0.5 | 0.906 |
| gist | independent | 0.5 | 0.813 |
| glove | correlated | 0.1 | 0.926 |
| glove | correlated | 0.5 | 0.909 |
| glove | independent | 0.1 | 0.912 |
| glove | independent | 0.5 | 0.925 |
| deep | correlated | 0.01 | 0.917 |
| deep | correlated | 0.1 | 0.900 |
| deep | correlated | 0.5 | 0.889 |
| yfcc | native | 0.0042 | 0.896 |

## Interpretation

A clean structural audit does not prove that the reported experiment is correct. Reproduce on the original datasets before making stronger claims.
