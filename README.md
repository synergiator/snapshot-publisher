# Snapshot Publisher

Independent packaging, verification and distribution of externally built OSS integration snapshots. First reference project: Apache CloudStack Terraform Provider. This is a starter repository, not a working publisher.

**Boundary:** RCO's work ends at the selected PR set and validated integration build. This repository starts from its outputs (or equivalent CI/manual artifacts). It never modifies RCO or upstream, selects PRs, resolves conflicts, or claims upstream release authority.

## Start here
1. Read [AGENTS.md](AGENTS.md).
2. Read [the shadow candidate definition](docs/SHADOW-CANDIDATE.md) — what a candidate is, the two tiers, and the naming rules Terraform clients enforce.
3. Review the [prerequisite investigation](docs/PREREQUISITES.md) with its evidence and two standing blockers.
4. Implement the [contract and architecture](docs/ARCHITECTURE.md) in milestone order.
5. Use the [acceptance plan](docs/ACCEPTANCE.md) as the definition of done.

The first real candidate is
[`candidates/cloudstack-terraform-provider/0.7.0-shadow.224ce17/`](candidates/cloudstack-terraform-provider/0.7.0-shadow.224ce17/README.md):
eight open PRs integrated onto `apache/cloudstack-terraform-provider` `main`, built
and acceptance-tested as one tree. It is Tier 1 (evidence), because no trusted
signature exists and the rights of two third-party unmerged contributions are
unsettled.

```sh
make check   # offline scaffold sanity check; not publisher functionality
```

The example manifest, schema, policy and configuration are provisional implementation inputs. The example is synthetic and deliberately ineligible for publication. No credentials, real release, or upstream changes are included.

Licensed under the Apache License 2.0 (see [LICENSE](LICENSE)). The license covers this publisher only: it grants no rights to any upstream project's code, marks or unmerged contributions, which are assessed separately per integration under the rights gate.
