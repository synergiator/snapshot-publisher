# Coding agent instructions

## Mission
Build a small standalone CLI for publishing independently integrated OSS snapshots, consuming built artifacts from RCO, arbitrary CI or manual workflows. Initial project adapter: CloudStack Terraform Provider. Operate exclusively in this repository. Do not extend or modify RCO; no shared runtime, database, lifecycle, assignment of PRs, merge optimization or upstream release management.

## Execution order
- **M0 Research:** fill docs/PREREQUISITES.md with actual evidence (URLs/commit SHAs, date, findings, status). Inspect actual upstream packaging and actual RCO outputs read-only; do not assume schemas. Choose language/toolchain, explain tradeoffs in an ADR. If evidence or access is missing, mark blocked and continue only with unrelated local work.
- **M1 Contract/core:** finalize versioned JSON schema and generic adapter, RCO importer only after inspecting its actual format. Validate, hash, apply policy, report deterministic diagnostics. Build local fixture tests before network adapters.
- **M2 Bundle:** package source/binaries plus metadata, licenses, test evidence, SBOM, checksums and signature/provenance; implement verification and local distribution. No secrets in untrusted build environment; no implicit rebuilds. Test idempotency and immutability.
- **M3 P0 distribution:** GitHub prerelease in an explicitly authorized publisher-controlled repository; Terraform/OpenTofu filesystem mirror. Start with mocked calls, dry runs and dedicated test environments; never publish without explicit authorization.
- **M4 P1:** network mirror (static HTTPS protocol), only after P0 acceptance. OCI and independent registries are P2, intentionally deferred.
- **Close:** update docs and test evidence, show what passed/skipped/blocked, commands, decisions and remaining risks. Never report fictional success.

## Operating rules
- Read docs/ARCHITECTURE.md, docs/PUBLICATION.md, docs/TERRAFORM.md and docs/ACCEPTANCE.md before coding.
- Prefer small, composable modules, standard libraries and mature tooling; no service, DB or orchestrator in MVP.
- Keep validation/packaging credentials-free; signing/publishing trusted and isolated. Treat all imported metadata and binaries as untrusted.
- Public publication is a separate explicit command and must fail closed. No auto-publishing on merge, check, package or CI. Dry run must not mutate remote state.
- Preserve original provider identity only under deliberate local mirror opt-in; never impersonate upstream or replace stable version binaries.
- Do not use production CloudStack for tests. Do not bypass missing rights, evidence, required tests, or signatures.
- Record dependencies, versions, commands and reproducibility scope. No claims of official approval, production readiness, or reproducible binaries without evidence.
