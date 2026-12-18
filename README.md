# Snapshot Publisher

Independent packaging, verification and distribution of externally built OSS integration snapshots. First reference project: Apache CloudStack Terraform Provider. This is a starter repository, not a working publisher.

**Boundary:** RCO's work ends at the selected PR set and validated integration build. This repository starts from its outputs (or equivalent CI/manual artifacts). It never modifies RCO or upstream, selects PRs, resolves conflicts, or claims upstream release authority.

## Start here
1. Read [AGENTS.md](AGENTS.md).
2. Complete [prerequisite investigation](docs/PREREQUISITES.md) with evidence and choose an implementation language.
3. Implement the [contract and architecture](docs/ARCHITECTURE.md) in milestone order.
4. Use the [acceptance plan](docs/ACCEPTANCE.md) as the definition of done.

```sh
make check   # offline scaffold sanity check; not publisher functionality
```

The example manifest, schema, policy and configuration are provisional implementation inputs. The example is synthetic and deliberately ineligible for publication. No credentials, real release, or upstream changes are included.

Licensed under the Apache License 2.0 (see [LICENSE](LICENSE)). The license covers this publisher only: it grants no rights to any upstream project's code, marks or unmerged contributions, which are assessed separately per integration under the rights gate.
