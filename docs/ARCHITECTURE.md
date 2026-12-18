# Architecture and artifact contract

```
RCO / external CI / manual snapshot -> input adapter -> normalized manifest
  -> integrity + prerequisite + policy gates -> package -> verify
  -> explicit publish -> local / GitHub / Terraform mirror
```

## Interfaces
- InputAdapter: normalize producer metadata, never synthesize missing evidence.
- ProjectAdapter: packaging conventions/platform requirements; generic and Terraform provider.
- ArtifactVerifier: safe traversal, file hashes, source/test evidence, verification results.
- PublicationPolicy: evaluate facts and trusted approvals; produce structured blockers/warnings.
- ArtifactPackager: consume existing artifacts, stable inventory; optional isolated build delegate only if explicitly configured.
- Signer: trusted signing and independent verification; pluggable GPG or Sigstore depending on M0.
- DistributionAdapter: plan, inspect existing version/digest, publish, verify remote result, withdrawal procedure.

Use interfaces within one process, not microservices. Source paths are relative to manifest root; reject traversal, symlinks, duplicate/colliding names, unexpected archives and unsafe expansion. No arbitrary commands from input. Schema validation is necessary but not sufficient for trust.

## Contract
Initial JSON Schema: schemas/integration-v1.schema.json. Example: examples/generic/integration.json. Adapt after inspecting RCO actual outputs. Keep explicit schema versions and migration/compatibility policy. Include exact base and integration identity, ordered PR head commits, artifact inventory with sizes/hashes/platforms, source archive, build configuration/environment and test evidence, dependencies/SBOM input, rights evidence, skips and limits. A producer's assertions are not authorization or independently established facts.

Use deterministic identity derived from canonical source repository/base/resulting tree, ordered exact PR heads, pinned build inputs/config. Exclude timestamps from identity. Separately compute content digest over immutable bundle inventory; if same version maps to different content, fail. Document canonical serialization, hash algorithm and versioning; test stability. Deterministic identity does not prove reproducible binaries.

## CLI (proposed)
```sh
snapshot-publisher doctor --config publisher.json
snapshot-publisher validate --input integration.json
snapshot-publisher package --input integration.json --output ./snapshot
snapshot-publisher verify --bundle ./snapshot
snapshot-publisher publish --bundle ./snapshot --target github --dry-run
snapshot-publisher publish --bundle ./snapshot --target github
snapshot-publisher mirror --bundle ./snapshot --output ./mirror
```
All commands support machine-readable results, stable diagnostic codes and meaningful exit status. Distinguish invalid inputs, gate blockers, missing prerequisites and transport failure. A dry run may read authorized metadata but never mutate. Signing is explicit in a trusted step. Require explicit publication approval/config, verify target allowlist and bundle again before upload.
