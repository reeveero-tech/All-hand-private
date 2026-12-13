# All-hand-private: AGOS evidence repository (PRIVATE)

This repository is the private archive for the AGOS isolated-OSS-environment work. The code lives in the public
repository [reeveero-tech/All-hand](https://github.com/reeveero-tech/All-hand). This repository holds only the
**detailed evidence** that must not be published there:

| Path | Content | Written by |
|---|---|---|
| `scans/<commit-sha>/` | CycloneDX SBOM, Grype JSON per target, `manifest.json` (commit, image digests, tool versions, SHA-256 of every file), gate summary | workflow `evidence-scan.yml` |
| `reports/environment/` | environment readiness reports (gates A–H) per run | reviewed PR |
| `reports/egress/` | egress proxy / netns bypass test logs | reviewed PR or CI |
| `evidence/gates/` | per-gate evidence index (what proves what, with links to the files above) | reviewed PR |
| `evidence/receipts/` | exported, redacted receipts | reviewed PR |
| `policies/` | retention, access and naming rules for this repository | owner |

**Never commit here:** secrets, tokens, keys, `.env` files, production server data, personal data, or raw logs
from the production server. The same gitleaks rule set as the public repository applies (see `.gitignore`).

Why the name is `All-hand-private` and not `All-hand`: see [`REPO_DECISIONS.md`](REPO_DECISIONS.md).
