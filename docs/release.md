# Releases and repository settings

**This repository** (`MarketMage/marketmage-plugins`) is where MarketMage is developed and released. It started on 30 Nov 2026 as one fresh commit, from MarketMage 0.4.29.

**Which account runs the commands.** Every command runs as **marketmage-dev**, the MarketMage organization's own account (its `gh` login is labelled `MarketMage`). Commits and pushes always come from it, so the history shows MarketMage only. Check the active account first, because other sessions switch accounts too:

```bash
gh auth switch --user MarketMage
gh auth status        # the active account must be marketmage-dev
```

## What ships

- **The plugin users install is `marketmage/`.** It holds about 84 files (1.3 MB). The shared references ship once, in `marketmage/shared/`. `scripts/check.py` keeps the folder at or under 150 files and 2 MB in CI.
- **The marketplace's `source` is `./marketmage`.** So `/plugin marketplace add MarketMage/marketmage-plugins` then `/plugin install marketmage@marketmage` installs `marketmage/`. The scripts read the plugin folder from that field.
- **License:** PolyForm Shield 1.0.0, the official text verbatim, with `Required Notice: Copyright (c) 2026 Extoris LLC (https://marketmage.io)`.
- **Icon:** `marketmage/.claude-plugin/icon.png`.

## Release zips

Every version is also published as a zip, for people who install with **Upload plugin**.

- **How it runs:** `.github/workflows/release.yml` runs on every push to `main` (or by hand: **Actions → release → Run workflow**). It reads `version` from `marketmage/.claude-plugin/plugin.json`. If the tag `v<version>` doesn't exist yet, it:
  - zips the **contents** of `marketmage/`, so `.claude-plugin/plugin.json` sits at the top of the zip;
  - creates the tag and a release named `MarketMage <version>`;
  - attaches `marketmage.zip`.
- **To release:** bump `version` in `plugin.json` in the PR and merge it.
- **The stable link:** the asset is always named `marketmage.zip`, so https://github.com/MarketMage/marketmage-plugins/releases/latest/download/marketmage.zip serves the newest version. The site's download page reads the version and size from the latest release when the site is built, so rebuild and deploy the site after a release.
- **Redo a release:** delete the release and its tag (`gh release delete v<version> --cleanup-tag --yes`), then run the workflow by hand.

## Repository settings

**Branch protection on `main`:**
- changes go through pull requests;
- the `check` workflow must pass;
- no force-pushes and no deletion.

```bash
gh api -X PUT repos/MarketMage/marketmage-plugins/branches/main/protection --input - <<'EOF'
{
  "required_status_checks": { "strict": true, "contexts": ["check"] },
  "enforce_admins": false,
  "required_pull_request_reviews": { "required_approving_review_count": 0 },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "required_linear_history": false,
  "required_conversation_resolution": true
}
EOF
```

**Secret scanning, push protection and private vulnerability reporting:**

```bash
gh api -X PATCH repos/MarketMage/marketmage-plugins --input - <<'EOF'
{ "security_and_analysis": {
    "secret_scanning": { "status": "enabled" },
    "secret_scanning_push_protection": { "status": "enabled" } } }
EOF
gh api -X PUT repos/MarketMage/marketmage-plugins/private-vulnerability-reporting
```

**Test the public install** in a clean config:

```bash
export CLAUDE_CONFIG_DIR=$(mktemp -d)
claude plugin marketplace add MarketMage/marketmage-plugins
claude plugin install marketmage@marketmage
claude plugin list
unset CLAUDE_CONFIG_DIR
```
