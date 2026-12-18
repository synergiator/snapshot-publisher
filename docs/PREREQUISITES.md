# Prerequisite investigation (M0)

For each row, record exact source URL and pinned revision/tool version, date, finding, evidence path, status (verified / blocked / not applicable), and remediation. All are initially OPEN. A plausible README claim is not sufficient for publication eligibility.

| Area | Verify | Status |
|---|---|---|
| Upstream | Actual source repo, release repo, release governance, official artifact naming/version rules | OPEN |
| Rights | License at integrated revision, LICENSE/NOTICE, third-party notices, modified-file notices, licensing of every incorporated unmerged contribution, trademark naming | OPEN |
| Source | Base SHA, included PR head SHAs and order, integration commit/tree ID, complete source archive | OPEN |
| Artifact | Exact binaries/platforms, hashes, source-to-binary evidence, build configuration/toolchain/dependencies | OPEN |
| Validation | Test commands, results, logs, skipped/failed tests, limitations and required suites | OPEN |
| RCO | Inspect real existing outputs and ownership; map fields and list gaps; no changes to RCO | OPEN |
| Distribution | Explicit publisher-owned destination, permissions, prerelease and immutability behavior, quotas, retention/cost | OPEN |
| Trust | Signing backend, expected signer identity, verification trust roots, attestation availability and provenance limitations | OPEN |
| CloudStack | Inspect go.mod, GoReleaser config, CI, binary naming/platforms, official provider address and version rules | OPEN |
| IaC clients | Terraform/OpenTofu versions, hostnames, packed mirror structure, exact prerelease pin, lock hashes, schema/state compatibility | OPEN |
| Acceptance | Dedicated non-production backend, credentials isolation, test scope and cleanup; availability | OPEN |
| Hosting | Optional P1 HTTPS static hosting, access controls, index atomicity and rollback/withdrawal | OPEN |

## Preliminary review (not a completed gate)
The upstream README describes GoReleaser and separate source and release repositories. Never reuse its upstream release target. HashiCorp and OpenTofu document opt-in provider mirrors and lockfile workflows. ASF release policy separates official release governance from redistribution; inspect rights and marks for the precise integration. These findings do not establish that actual input artifacts, licensing, capabilities or authorization are available.

## First deliverables
- Evidence ledger populated above; explicitly identify unmet blockers.
- ADR: compare viable implementation languages for portable CLI, schema validation, archive safety and signing integrations; choose one. Set up pinned toolchain/deps, lint/test and offline CI.
- RCO mapping report (input fields available/missing, sample redacted manifest); if unavailable, implement generic only and leave RCO acceptance pending.
- Publisher configuration and release destination allowlist, with no secrets committed.

See [reference shortlist](REFERENCES.md). Recheck current official docs and actual pinned repository revision.
