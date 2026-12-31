---
name: terraform
description: Changes infrastructure with Terraform or OpenTofu without destroying what holds data, and keeps secrets out of the state. Use it when you write or review .tf files, read a plan, rename or remove a resource, bring in something that already exists, or set up where the state is kept.
license: MIT
metadata:
  version: "1.0"
---

# Terraform and OpenTofu

The code is the wish, the state is what the tool believes, the cloud is what exists. Damage happens where they differ.

1. **Nothing is applied or destroyed, and no state is changed, before the person has seen the plan and where it lands.** Show both and wait for a yes to this plan:
   ```sh
   terraform workspace show
   aws sts get-caller-identity --query Account   # or your cloud's command
   terraform plan -out=tfplan
   terraform show tfplan
   ```
   Read the provider block too: it may use another account than your shell. `terraform apply tfplan` asks no further question. `tfplan` holds secrets in clear text, so keep it out of git.
2. **Use the project's tool and versions:** `terraform` or `tofu`, `required_version`, `.terraform.lock.hcl`. Take arguments from the documentation of the locked provider version, not from memory.
3. **Read what goes away.** Search the plan for `destroy` and `forces replacement`. Name each one in plain words: "replaces the database, its data is gone". If the plan changes things you did not touch, somebody changed them by hand. Ask before you overwrite that.
4. **Rename with a `moved` block.** A new name, a move into a module, or `count` turned into `for_each` otherwise means destroy and create.
   ```hcl
   moved {
     from = aws_s3_bucket.files[0]
     to   = aws_s3_bucket.files["invoices"]
   }
   ```
5. **Let go without destroying.** Deleting a block destroys the real thing, even with `prevent_destroy`, because that rule is deleted along with it. Replace the block:
   ```hcl
   removed {
     from = aws_db_instance.main
     lifecycle {
       destroy = false
     }
   }
   ```
   Also switch on the provider's own protection, such as `deletion_protection`.
6. **Keep secrets out.** `sensitive = true` only hides a value on the screen; the state still holds it. Before you add a password or key, or set up a backend, read `references/state-and-secrets.md`.
7. **Mind the version sign:** `~> 6.75` lets 6.80 in, `~> 6.75.0` does not.
8. **Leave `-target` for repairs.** It hides drift, and a targeted destroy takes more than the one resource. Run a full plan afterwards.
9. **A `check` block only warns.** To stop a run, use `validation` or `precondition`. `terraform test` creates real resources unless the `run` block says `command = plan`.

**Stop and ask** at every replaced or destroyed database, disk, bucket, address or key, and before `force-unlock`, `import` or any `state` command that writes.

Done when the plan showed only what was intended, each removal was agreed by name, and a second plan after the apply shows no changes.
