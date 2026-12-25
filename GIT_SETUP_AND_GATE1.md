# Git Setup and Gate 1 Evidence Guide

Gate 1 (mandatory verification gate): unedited textual or screenshot Git log showing distributed commits from **all 5 members using USM student email addresses**.

## 1. One-time per-clone setup (run inside the cloned repo folder)

```bash
git config user.name "Lim Chin Jiek"
git config user.email "jieklc@student.usm.my"
```

Each member uses their own exact row:

| Member | `git config user.name` | `git config user.email` |
|---|---|---|
| Lim Chin Jiek | `"Lim Chin Jiek"` | `jieklc@student.usm.my` |
| Gabriel Gan Heng Qing | `"Gabriel Gan Heng Qing"` | `gabzerhq@student.usm.my` |
| Chiew Yee Fan | `"Chiew Yee Fan"` | `chiewyeefan@student.usm.my` |
| Aly Irwanshah Bin Azman | `"Aly Irwanshah Bin Azman"` | `irwanchiew@student.usm.my` |
| Muhammad Yusri Bin Epiyusra | `"Muhammad Yusri Bin Epiyusra"` | `myusri06@student.usm.my` |

Also add your USM email on GitHub: **Settings → Emails → Add email address**, verify it. Check before every push:

```bash
git log -3 --format='%h | %an | %ae | %ad | %s'
```

## 2. Branch and PR workflow (mirrors Report 1 SPEM code-review process)

1. Pull latest main: `git checkout main && git pull origin main`
2. Create branch: `git checkout -b task1/lim-capability-profile`
3. Edit files, then stage explicitly: `git add task1-assessment/02-capability-profile.md`
4. Commit with conventional prefix: `git commit -m "docs(task1): add SPICE capability ratings and evidence citations"`
5. Push branch: `git push -u origin task1/lim-capability-profile`
6. Open Pull Request on GitHub, assign at least 1 non-author reviewer, respond to review comments, then merge.

Aim for **at least 4–6 meaningful non-merge commits per person** across different days/deliverables (draft, evidence update, revision after review, final polish) — never backdate or fake commits.

## 3. Exporting unedited Gate 1 evidence (owner: Muhammad Yusri)

Run on `main` after final merge and save outputs into `evidence/`:

```bash
git log --format=fuller --decorate > evidence/commit-log-unedited.txt
git shortlog -sne > evidence/commit-author-summary.txt
git log --format='%ae' | sort | uniq -c > evidence/commit-email-counts.txt
```

Audit that **no commit on main used a Gmail or noreply address**:

```bash
git log --format='%ae' | sort -u
```

Screenshot on GitHub: **Repository → Commits** (filter author by each member, or capture full list) and **Insights → Contributors**, keeping dates and author names visible. Paste 1–1.5 pages of excerpts/screenshots in the report's Gate 1 appendix (within the 30-page cap) and link the full files in this repo.
