# Prerequisite investigation (M0)

For each row, record the exact source URL and pinned revision/tool version, date,
finding, evidence path, and status. A plausible README claim is not sufficient for
publication eligibility.

Status values: **verified** (checked against the actual artifact or source),
**blocked** (checked and found unavailable or unsettled), **open** (not yet
checked), **n/a** (does not apply to this candidate).

Investigation date: 2026-12-19. Reference candidate:
`candidates/cloudstack-terraform-provider/0.7.0-shadow.224ce17/`.

| Area | Finding | Status |
|---|---|---|
| Upstream | Source repo `github.com/apache/cloudstack-terraform-provider`. Separate release repo exists and is governed by ASF GPG/SVN (`performrelease.sh`), so the publisher never targets it. Base under test: `bcd7ac3`. | verified |
| Rights | Apache-2.0. `LICENSE` present at the repository root (11359 bytes) and inside every archive. **No `NOTICE` file exists at the integrated revision.** Of the 8 integrated PRs, 6 are authored by `synergiator`; `#218` (`sidshas03`) and `#323` (`sureshanaparti`) are third-party unmerged contributions. | blocked |
| Source | Base `bcd7ac3`, integration `224ce17` (tree `3a469fd1`), 8 PR heads recorded individually in the manifest. Source archive `sources/…SOURCE.tar.gz`, sha256 `78ba8be3…`, reproduced byte-identically twice via `git archive`. | verified |
| Artifact | 3 archives retained (`linux_amd64`, `linux_arm64`, `darwin_arm64`), all `sha256sum -c` clean. 12 further targets were built and hashed but **not preserved**. Binary is static, `CGO_ENABLED=0`, stripped. | verified |
| Artifact identity | `main.go` declares no `version`/`commit` symbol, so goreleaser's `-X main.version`/`-X main.commit` write nothing and `go version -m` reports module `(devel)`. **The binary carries no version identity**; only the filename and the manifest do. | blocked |
| Validation | gofmt clean, vet/build exit 0, `go test ./...` ok, and 6 acceptance tests PASS on amd64 with simulator 4.22.0.0. See the candidate README for the exact list and timings. | verified |
| Validation limits | arm64 acceptance is impossible here: `apache/cloudstack-simulator:4.22.0.0` is a single-arch amd64 manifest and crash-looped under qemu with 13 SIGSEGVs. Upstream CI is amd64-only. arm64 is compile-verified only. | blocked |
| RCO | RCO at `synergiator/rco` is a scaffold: the CLI exposes help/version only, target interface unimplemented, no optimizer output format exists yet. The manifest here was therefore produced by the documented manual/incremental workflow, not imported from RCO. RCO remains unmodified. | blocked |
| Distribution | No GPG secret key exists in the build environment; goreleaser fails at `sign failed: … no entry for key "GPG_FINGERPRINT"`. Tier 1 (evidence) is publishable; Tier 2 (binaries) is not. | blocked |
| Trust | No signature and no attestation. `go version -m` yields a dependency list, which is a build observation rather than producer provenance. | blocked |
| CloudStack | `go.mod` declares `go 1.23.0`; `cloudstack-go v2.19.1` is the resolved SDK. GoReleaser builds 5 OS × 3 arch. Provider address in `main.go` is `registry.terraform.io/cloudstack/cloudstack`. | verified |
| IaC clients | OpenTofu 1.13.11 verified end to end against a packed filesystem mirror: the archive renamed to SemVer `0.7.0-shadow.224ce17` resolves and yields a stable `h1:` lock hash. Terraform CLI was not available on this host and was not tested. | verified |
| SemVer naming | Terraform/OpenTofu reject uppercase prerelease identifiers. Measured: `0.7.0-shadow.224ce17`, `0.7.0-snapshot`, `0.7.0-rc.1`, `0.7.0-alpha.1` resolve; `0.7.0-SNAPSHOT-224ce17`, `0.7.0-SNAPSHOT.224ce17`, `0.7.0-RC.1` do not. Goreleaser's snapshot `{{ .Version }}` is the failing form. | verified |
| Mirror hostname | Short address `cloudstack/cloudstack` resolves at `registry.opentofu.org`, so a `registry.terraform.io` mirror include never matches and the error misleadingly reads "no available releases match". Full address is required. | verified |
| Acceptance | No production CloudStack was touched. Simulator-only, on dedicated local infrastructure with teardown. | verified |
| Hosting (P1) | Not attempted; P0 filesystem mirror is the current target. | open |

## Preliminary review (not a completed gate)

Upstream uses GoReleaser with separate source and release repositories; the release
repository is ASF-governed and is never a publisher target. Terraform and OpenTofu
both document opt-in provider mirrors and lockfile workflows, and both were
exercised above for OpenTofu.

These findings establish what is present. They do not establish redistribution
rights for third-party unmerged contributions, nor a trusted signature, and both
remain publication blockers under `policies/default.json`.

## First deliverables

- Evidence ledger populated above: done, with two explicit blockers carried into
  the candidate manifest.
- ADR on implementation language: **still open.** No implementation exists, so no
  language has been chosen; the manifest was authored as data and validated by a
  standard-library-only checker.
- RCO mapping: blocked, because RCO produces no optimizer output yet (see above).
- Publisher configuration and release destination allowlist: not yet written;
  `examples/publisher.example.json` keeps `publication_enabled: false`.

See [reference shortlist](REFERENCES.md) and
[shadow candidate definition](SHADOW-CANDIDATE.md).
