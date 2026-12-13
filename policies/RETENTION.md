# Retention and archiving

| Data | Kept | Then |
|---|---|---|
| `scans/<sha>/` for commits that reached `main` of the public repository | 12 months | pruned by a reviewed PR that lists the removed SHAs in `policies/PRUNE_LOG.md`; Git history keeps the bytes |
| `scans/<sha>/` referenced by a gate decision or an exception | as long as the decision or exception, + 12 months | same |
| `reports/environment/`, `evidence/gates/` | permanently (they are the readiness record) | never pruned |
| `reports/egress/` | 24 months | pruned by reviewed PR |

- Scanner JSON is stored gzip-compressed (`*.json.gz`). The `manifest.json` next to it is stored uncompressed and
  carries the SHA-256 of each file before compression.
- One scan directory per commit SHA. A re-scan (newer vulnerability DB) is stored as `scans/<sha>/<UTC timestamp>/`,
  so earlier evidence is never overwritten.
- Repository size is checked at every run. Above 1 GiB, the owner decides whether to move older scans into
  release assets.
- Nothing here may contain secrets. If one is found: rotate it first, then rewrite history. Both steps are owner
  actions, recorded in `evidence/receipts/`.
