# Install SAVAS Profile V3.0

## Upgrade from V2.0 (recommended)

Your GitHub profile repository is `ArfaaTaj-savas/ArfaaTaj-savas`.

1. Back up your current README and assets, and pull the latest default branch of your existing profile repository. 
2. Extract the ZIP. Merge the **contents** of SAVAS-Profile-V3 into the root of the existing clone, including the hidden .github folder. Do not delete the existing folder contents or .git, and do not use a mirror/sync operation that removes files not present in the ZIP.
3. The archive intentionally omits all generated contribution and statistics SVGs: your V2 snake and 3D calendar remain unchanged, and the new workflow creates the stats files. Keep other existing custom files.
4. Review changes and commit them. On an existing default-branch clone:

   ```bash
   git status
   git diff
   git add README.md INSTALL.md assets/ certifications/ docs/ scripts/ profile-3d-contrib/ .github/workflows/snake.yml .github/workflows/profile-3d.yml .github/workflows/github-stats.yml
   git commit -m "Upgrade SAVAS GitHub profile to v3"
   git push
   ```

   Merge .gitignore manually if you already have custom rules. Do not force-push.
5. Open Actions → **GitHub Profile Stats** → Run workflow on the default branch. Wait for a successful run. This generates stats.svg and top-langs.svg. If you already have an older stats workflow, disable duplicate writers after reviewing them.
6. Refresh your profile once both files appear under assets/generated/. The new local cards no longer depend on the public github-readme-stats Vercel endpoint. A public-statistics workflow uses the built-in GITHUB_TOKEN; no separate PAT or paid hosting is needed.
7. The snake and 3D workflows continue updating as before; no rerun is necessary if their generated files are already present.

### Fresh installation

Make a public repository named exactly like your username if needed. Add the package's contents to the root of its default branch. Run **Contribution Snake**, **3D Contribution Calendar**, and **GitHub Profile Stats** manually once, waiting for each to succeed. Generated images will not appear before their workflows create them. A local validation check treats these paths as expected workflow outputs, not pre-created files.

### GitHub website alternative

In the [profile repository](https://github.com/ArfaaTaj-savas/ArfaaTaj-savas), use Add file → Upload files. Upload the extracted files, preserving the directory structure. Use Create new file for the hidden .github/workflows paths if the browser upload skips them. Do not upload the ZIP itself. Make sure unrelated files and existing generated contribution SVGs are preserved.

## Troubleshooting

- If an Action fails, check its log first. The statistics workflow explicitly fails on API-fetch errors instead of committing an error card.
- All three workflows use the same concurrency group to avoid conflicting updates and request repository contents write access. Repository action policies or branch rules may still block direct bot pushes. Review those policies without weakening unrelated security controls. 
- If the stats workflow succeeds but cards do not update immediately, check the default branch paths and refresh the GitHub profile; GitHub caches images.
- The streak graphic, profile views count and social badges are still external services. The profile views counter measures badge visits, not unique users. Statistics cards generated with GITHUB_TOKEN represent available public data and can differ from native contributions totals.
- Schedules run daily in UTC and may be delayed or paused by GitHub.

## Customize

The mascot is an original transparent animated GIF. To regenerate it locally, install Pillow and run `python scripts/make_mascot.py`. All other core graphics are editable SVGs. Update project stages and credentials only when supported by actual work. No new qualification or achievement has been added.

## Validation

Run from the repository root:

```bash
python -m pip install PyYAML Pillow
python scripts/validate.py
```

The package was checked locally; it has not been pushed to GitHub and its new stats workflow has not been executed on GitHub. Third-party action version tags are mutable: review upstream dependencies and pin trusted full commit SHAs if stricter supply-chain controls are required.

References:
- https://github.com/Platane/snk
- https://github.com/yoshi389111/github-profile-3d-contrib
- https://github.com/stats-organization/github-readme-stats-action
