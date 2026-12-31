# State, secrets and locks

Checked with Terraform 1.17 and OpenTofu 1.13. Look at `terraform version` first; the version each feature needs is given.

## Secrets

State and plan files hold every value the resources got, also those marked `sensitive`. `terraform output -json` and `terraform show -json` print them. Data sources end up in the state too.

From best to worst:

1. **Let the cloud make the secret.** For example `manage_master_user_password = true` on an AWS database. Terraform never sees it.
2. **Write-only arguments** (Terraform and OpenTofu 1.11). The value goes to the provider and is not stored:
   ```hcl
   # wrong: ends up in the state
   password = var.db_password

   # right, if the provider offers it
   password_wo         = var.db_password
   password_wo_version = 1
   ```
   Terraform cannot see that a write-only value changed. Raise the version number to send a new one. Declare the variable with `ephemeral = true`, otherwise a saved plan holds it.
3. **An ordinary argument**, with a state that only very few can read. Say so to the person.

A secret that was in the state stays in its older versions. Replace it at the provider; editing the state is not enough.

## Where the state is kept

```hcl
terraform {
  backend "s3" {
    bucket       = "example-tfstate"
    key          = "shop/prod/terraform.tfstate"
    region       = "eu-central-1"
    encrypt      = true
    use_lockfile = true
  }
}
```

- `use_lockfile` is off by default. The DynamoDB arguments do the same job in older projects and are deprecated. To change over, set both for a while.
- With the lock file, the role also needs to read, write and delete `<key>.tflock`.
- Turn on versioning for the bucket. It is the way back from a broken state.
- OpenTofu can encrypt state and plan itself. Without the key, nobody can read them again; settle where the key is kept first. Terraform has no such setting.

## Separate environments

Workspaces share the backend and the credentials. Use them for copies of the same thing, not as a wall between staging and production. For that, use a folder or a repository, a state and an account for each.

A cheap guard on AWS:

```hcl
provider "aws" {
  region              = "eu-central-1"
  allowed_account_ids = ["111111111111"]
}
```

A plan with the wrong credentials then stops.

## The lock file

- `.terraform.lock.hcl` belongs in git; `.terraform/` does not.
- When CI runs on another system than your machine, the lock file may lack its checksums: `terraform providers lock -platform=linux_amd64 -platform=darwin_arm64`. OpenTofu from 1.12 mostly collects them by itself.
- In CI use `terraform init -lockfile=readonly`. A new provider version then arrives through a pull request, not by accident.

## Bring in what already exists

Use an `import` block, which shows up in the plan, not the `terraform import` command, which writes at once. After importing, the plan has to show no change. Every line it still shows is a difference between your code and reality. Correct the code, not the cloud.

A provider can only be removed after its resources are gone from the state. Do it in two steps.

## When something is stuck

- **State is locked:** the message names who holds the lock and since when. Look whether that run is still going, above all in CI. `force-unlock` during a running apply lets two of them write.
- **An apply broke off:** do not repair by hand. Run a new plan and read it; what was created is normally in the state.
- **Before any command that writes the state,** keep a copy outside the repository: `terraform state pull > ../state-backup.json`. It holds secrets, so delete it afterwards, with the person's agreement.
- `state push -force` switches off the two checks that protect a newer or foreign state. Treat it as a last step, with a yes.
