# Gate 1 Evidence Checklist (Owner: Yusri; Everyone Checks Own Rows)

Gate 1 (mandatory verification gate): **unedited textual/screenshot log from a Git repository demonstrating distributed commits from all 5 team members using USM student email addresses.**

## Before Exporting
- [ ] All commits are on `main` via merged Pull Requests (merge commits also show author email; non-merge commits are the strongest proof).
- [ ] `git log --format='%ae' | sort -u` lists **only** our 5 `@student.usm.my` addresses (zero `@gmail.com`, zero `users.noreply.github.com`).
- [ ] Each member has meaningful commits on their own task files (not 5 commits by 1 person and 1 typo commit by each teammate — that hurts both Gate 1 perception and Peer Review 30 marks).
- [ ] Run the three export commands in `GIT_SETUP_AND_GATE1.md` and commit the raw `.txt` files **without editing a single line**.
- [ ] GitHub Commits page screenshots clearly show commit message, author profile/name, date and hash (`7-char`).
- [ ] `git shortlog -sne` screenshot/table included alongside raw text log.

## How Gate 1 Appears in Final PDF (within 1 page appendix)
- Repo URL (ensure repo visibility or include enough screenshots/logs so lecturer sees proof even if repo is private — public repo or temporarily public at submission is simplest; check with group whether public is OK, do NOT upload confidential company data).
- 5–10 lines of raw `git log --format=fuller` showing all 5 authors + USM emails (unmodified formatting) + `git shortlog -sne` summary table.
- 1 GitHub Contributors bar chart screenshot + link to full `evidence/commit-log-unedited.txt` in repo.
