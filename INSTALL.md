# Install SAVAS Profile V2.0

## Before you begin
Your profile repository is `ArfaaTaj-savas/ArfaaTaj-savas`. It must remain public with README.md at its root. Back up your existing files and preserve any unrelated content you want to keep. No account password, PAT, hosting service or paid infrastructure is required for the supplied workflows.

## Option A — Git and VS Code (recommended)
1. Extract the ZIP. Open a terminal in a working folder **outside** the extracted folder.
2. Clone your existing profile repository (skip if you already have a current local clone):

   ```bash
   git clone https://github.com/ArfaaTaj-savas/ArfaaTaj-savas.git
   cd ArfaaTaj-savas
   git pull --ff-only
   ```

3. Copy the **contents** of the extracted SAVAS-Profile-V2 folder into your clone, not the parent folder itself. Include the hidden `.github` folder. Do not replace or delete the clone's `.git` folder.
4. Review existing workflows, especially any older snake/metrics workflows. Disable or remove obsolete duplicates only after confirming you don't need them. Back up prior README and assets if you want to preserve them. Confirm that README.md, assets/, and .github/workflows/ are directly in the repo root.
5. Inspect the changes, then commit:

   ```bash
   git status
   git diff
   git add README.md INSTALL.md assets/ certifications/ docs/ scripts/ profile-3d-contrib/ .github/workflows/snake.yml .github/workflows/profile-3d.yml
   git commit -m "Upgrade SAVAS GitHub profile to v2"
   git push
   ```

   If your existing .gitignore does not contain the supplied rules, merge them manually and commit it. If your current branch does not track a remote, identify the intended default branch before pushing. Never force-push for this upgrade.

## Option B — GitHub website
1. Go to https://github.com/ArfaaTaj-savas/ArfaaTaj-savas.
2. On the repository's default branch, upload the contents of the extracted folder using Add file → Upload files. Preserve subdirectories and check that the hidden .github/workflows files are included; if needed, use Create new file with the complete nested path and paste each file's contents.
3. Commit the changes. Never upload the ZIP itself in place of its extracted files.

## Activate the two automations
1. Open the repository's **Actions** tab. If workflows are disabled, enable them.
2. In repository Settings → Actions → General, ensure the action policy permits the listed external actions and the workflow token can write repository contents. Each supplied workflow explicitly requests contents: write. Branch protection or rulesets may still disallow direct bot pushes; review these policies instead of weakening unrelated security controls.
3. Select **Contribution Snake** → Run workflow → Run workflow (use default branch). Confirm green success.
4. Select **3D Contribution Calendar** → Run workflow. Confirm green success.
5. Refresh your GitHub profile. The three initial placeholders should be replaced with real contribution graphics on the default branch.
6. The workflows then run daily (UTC). GitHub schedules can be delayed, and inactivity or repository policies can disable scheduled runs.

Both workflows write only generated files and share a concurrency group to reduce simultaneous pushes. The built-in GITHUB_TOKEN is issued automatically by GitHub. Do not embed secrets in the README or workflows. Generated SVGs are committed to the default branch; a separate output branch or GitHub Pages deployment is unnecessary.

## Customize
- Edit README.md for your actual dates, availability, focus and profile links.
- Replace project status or add repository URLs in docs/projects.md only when supported by your actual work. For status changes, update the matching SVG card label and README alt text.
- Add public, verified records to certifications/credentials.json and certifications/README.md; use the example schema as a starting point. Keep professional exams distinct from training certificates.
- The banner, terminal, footer and project cards are self-contained editable SVGs.
- Optional stats cards and technology badges are external services. If an image stalls or fails, remove that image or wait for its service to recover.

## Validation and troubleshooting
From the extracted repository root, optionally install PyYAML and run:

```bash
python -m pip install PyYAML
python scripts/validate.py
```

If an Actions run fails, inspect the failed step. Check the default branch checkout, token permissions, branch rules, and upstream action availability. Re-run after fixing the cause. For a 3D API resource limit, try lowering the action's MAX_REPOS environment variable. Confirm the files listed in README.md exist on your default branch.

The starter archive was checked locally; it was not uploaded to your GitHub account and the real generation jobs were not executed. Action version tags are mutable; for stricter supply-chain controls review upstream changes and pin trusted full commit SHAs. The current workflow implementations follow the documented interfaces of:
- https://github.com/Platane/snk
- https://github.com/yoshi389111/github-profile-3d-contrib
