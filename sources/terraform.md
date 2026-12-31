Current on 2026-12-31: Terraform 1.17.3, OpenTofu 1.13.14, AWS provider 6.75.0. The order of the steps and what counts as a reason to stop are our judgement.

| Claim | Source | Version | Checked |
|---|---|---|---|
| A saved plan is applied without a question | https://developer.hashicorp.com/terraform/cli/commands/apply | 1.17 | 2026-12-31 |
| Saved plans hold sensitive values in clear text | https://developer.hashicorp.com/terraform/cli/commands/plan | 1.17 | 2026-12-31 |
| `prevent_destroy` has no effect once the block is removed; `destroy = false` | https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle, https://developer.hashicorp.com/terraform/language/state/remove | 1.17 | 2026-12-31 |
| `moved` block | https://developer.hashicorp.com/terraform/language/block/moved | 1.17 | 2026-12-31 |
| `~>` lets only the last part of the version rise | https://developer.hashicorp.com/terraform/language/expressions/version-constraints | 1.17 | 2026-12-31 |
| `-target` is for exceptional cases and can hide drift; a targeted destroy includes more than the one resource | https://developer.hashicorp.com/terraform/cli/commands/plan#resource-targeting, https://developer.hashicorp.com/terraform/cli/commands/destroy | 1.17 | 2026-12-31 |
| A failed `check` is a warning | https://developer.hashicorp.com/terraform/language/block/check | 1.17 | 2026-12-31 |
| `run` blocks in tests apply by default | https://developer.hashicorp.com/terraform/language/tests | 1.17 | 2026-12-31 |
| `sensitive` values are in state and plan; `output -json` prints them; `ephemeral` variables are left out | https://developer.hashicorp.com/terraform/language/manage-sensitive-data | 1.17 | 2026-12-31 |
| `show -json` prints sensitive values | https://developer.hashicorp.com/terraform/cli/commands/show | 1.17 | 2026-12-31 |
| Values that are read land in the state as well | https://github.com/hashicorp/terraform-provider-vault/blob/main/website/docs/index.html.markdown | current | 2026-12-31 |
| Write-only arguments and their version arguments | https://developer.hashicorp.com/terraform/language/manage-sensitive-data/write-only | 1.11 and later | 2026-12-31 |
| Write-only arguments in OpenTofu | https://github.com/opentofu/opentofu/blob/v1.11/CHANGELOG.md | 1.11 | 2026-12-31 |
| `password_wo`, `manage_master_user_password`, `deletion_protection` | https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/db_instance | 6.75.0 | 2026-12-31 |
| `allowed_account_ids` | https://registry.terraform.io/providers/hashicorp/aws/latest/docs | 6.75.0 | 2026-12-31 |
| `use_lockfile` is off by default, DynamoDB locking is deprecated, both can be set together, rights on the lock file, bucket versioning | https://developer.hashicorp.com/terraform/language/backend/s3 | 1.17 | 2026-12-31 |
| State encryption in OpenTofu; nothing can be read without the key | https://opentofu.org/docs/language/state/encryption/ | 1.13 | 2026-12-31 |
| Workspaces are not for separate credentials | https://developer.hashicorp.com/terraform/language/state/workspaces | 1.17 | 2026-12-31 |
| Checksums for other platforms; `-lockfile=readonly` | https://developer.hashicorp.com/terraform/cli/commands/providers/lock, https://developer.hashicorp.com/terraform/cli/commands/init | 1.17 | 2026-12-31 |
| OpenTofu collects the checksums for all platforms | https://github.com/opentofu/opentofu/blob/v1.12/CHANGELOG.md | 1.12 | 2026-12-31 |
| A provider's resources have to go before the provider block | https://developer.hashicorp.com/terraform/language/modules/develop/providers | 1.17 | 2026-12-31 |
| What a lock records (who, when) | https://github.com/hashicorp/terraform/blob/main/internal/states/statemgr/locker.go | 1.17 | 2026-12-31 |
| `state push` checks and `-force` | https://developer.hashicorp.com/terraform/cli/commands/state/push | 1.17 | 2026-12-31 |
