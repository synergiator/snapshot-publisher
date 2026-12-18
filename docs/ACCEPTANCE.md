# Acceptance / test matrix

| Milestone | Test and evidence required |
|---|---|
| M0 | Evidence ledger and missing-prerequisite diagnostics; ADR; actual upstream pinned revision and RCO mapping or explicit blocker |
| M1 | Generic non-Terraform fixture and actual RCO artifact normalized independently; no RCO changes; reject unsupported schema, absent provenance, duplicate PR IDs, bad hashes, failed required tests, missing rights |
| M1 | Negative path/symlink/ZIP traversal and size limit tests; no command execution from manifest; deterministic identity across runs; changed source/build settings change ID |
| M2 | Bundle source, binaries, applicable notices, SBOM, test report, provenance, immutable digest, checksum and signed inventory; verify using independently configured signer; tamper/extra/missing files rejected |
| M2 | Unsigned or untrusted signature blocked for public publication; unavailable acceptance disclosed and blocked unless explicit experimental policy; generic fixture end-to-end local |
| M3 | Explicit dry run no remote writes; test owned repo allowlist and upstream source/release denylist; mock upload failures, digest mismatch, existing version collision, concurrency and resume handling |
| M3 | Authorized GitHub prerelease verification against remote assets (no latest stable); same digest no-op, different digest rejected; no upstream changes; if no authorization, report pending, not passed |
| M3 | Terraform and OpenTofu clean init with actual eligible provider from local mirror, exact version, lock/hash validation, no official binary substitution; schema/state comparison and rollback limits documented |
| M3 | Dedicated CloudStack acceptance test, or truthful skip/experimental policy handling; no production backend; at least one separate non-Terraform example |
| M4 | Static HTTPS mirror works with both clients, protocol indexes correct, no race/inconsistent index, withdrawal documented and tested |

Test layers: offline unit and integration, adversarial fixture tests, mock API tests, explicitly gated live distribution tests, optional real CloudStack acceptance. Record command, tool versions, environment, status and evidence. Never conflate mocked, skipped or unrun tests with live success.

MVP = M0–M3 P0, with any unavailable external prerequisites clearly called out as blockers. P1/P2 never required for local P0 progress.
