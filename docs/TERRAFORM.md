# CloudStack provider distribution adapter

Reference source: https://github.com/apache/cloudstack-terraform-provider
Expected provider identity for Terraform: cloudstack/cloudstack (verify full hostname and OpenTofu behavior; do not assume same defaults). Actual upstream publication repo differs from source repo. Inspect pinned go.mod, GoReleaser settings, provider naming, version injection and supported platforms. Use input binaries as-is; do not rename a binary into dishonest version claims. If additional build needed, explicitly delegate to isolated adapter with recorded inputs, no publish settings; verify resulting binary version and package.

Choose a unique, compatible SemVer prerelease, e.g. 0.6.0-synergiator.20261218.1 (illustrative, not a real version); reserve namespace and test conflict check. Never overwrite upstream versions. Preserve provider address with explicit opt-in where client supports it; an independent registry namespace can require state migration. Require exact version constraint, not range.

P0 packed filesystem mirror: implement documented hostname/namespace/type directories and ZIP naming, verify provider executable and platform contents. P1 static HTTPS mirror: index and version JSON per official network mirror protocol, correct artifact URLs/hashes, coherent atomic updates. Check protocol against both clients.

Example Terraform configuration (illustrative version/address; use tested values):
```hcl
terraform {
  required_providers {
    cloudstack = {
      source  = "registry.terraform.io/cloudstack/cloudstack"
      version = "= 0.6.0-synergiator.20261218.1"
    }
  }
}
```
Separate test-only CLI config:
```hcl
provider_installation {
  filesystem_mirror {
    path = "/absolute/path/to/verified/mirror"
    include = ["registry.terraform.io/cloudstack/cloudstack"]
  }
  direct {
    exclude = ["registry.terraform.io/cloudstack/cloudstack"]
  }
}
```
Set TF_CLI_CONFIG_FILE in isolated environment; test equivalent OpenTofu configuration and resolved address. Verify signed bundle beforehand; lock exact mirror hashes using documented lock commands, test clean init and checksum mismatch rejection. Do not weaken existing official lockfiles or silently replace trusted binaries.

Test schema extraction and compare with known official baseline, state upgrade/backward compatibility in disposable workspaces, switching back and lockfile restoration. Preserve backups; no guarantee of safe downgrade or state compatibility. Run provider acceptance only against dedicated non-production CloudStack infrastructure with cleanup. If unavailable, record skip and gate public publication per policy.
