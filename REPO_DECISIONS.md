# Repository decisions (2026-12-13)

## Location: `reeveero-tech/All-hand-private`

- The owner account `reeveero-tech` is a **personal account on the Free plan** and belongs to **no organization**
  (checked through the GitHub API on 2026-12-13). The AGOS code lives under this account, so the evidence lives
  next to it under the same single owner: no new account and no organization were created, because that is an
  account-level decision for the owner.
- The requested name `All-hand` is **already taken** under this owner by the public code repository. GitHub names
  are unique per owner, so the exact name is impossible without renaming or moving the existing repository, and the
  directive forbids changing the existing repositories. The nearest unambiguous name is `All-hand-private`.
- Owner action if the exact name `All-hand` is required: create a GitHub organization (e.g. `agos-…`) and transfer
  or re-create this repository there as `All-hand`.

## Visibility: Private

`private: true`, `visibility: private` (API, 2026-12-13). Wiki, projects and issues are off: evidence goes through
Git and PRs only.

## Access (least privilege)

- No collaborators, no deploy keys, no repository secrets. The only identity with access is the owner.
- GitHub Actions: default `GITHUB_TOKEN` permissions **read**. Only GitHub-owned actions are allowed. The single job
  that writes (`evidence-scan.yml`, job `archive`) requests `contents: write` explicitly and writes only to the
  `evidence` branch, never to `main`.
- The workflow reads the public repository anonymously (it is public). No token for another repository is stored.

## Branch protection: BLOCKED by the plan (not bypassed)

Protected branches and rulesets on **private** repositories require GitHub Pro (personal) or Team (organization).
On the Free plan the API answers `403 Upgrade to GitHub Pro or make this repository public to enable this feature`
(observed for this repository and for `reeveero-tech/sovereign_ai`). The agent did not make the repository public
and did not change the plan.

Until the owner upgrades, the compensating controls are: a single owner with no collaborators, a `main` branch
changed only by reviewed PRs (by convention, not enforced), and CI that writes only to the `evidence` branch.

Owner action (a purchase, so it needs the owner): upgrade to GitHub Pro, or create an organization on the Team plan.
Then apply `policies/branch-protection.json`: one approving review, code-owner review, required check `validate`,
no force-push, no deletion, and linear history.
