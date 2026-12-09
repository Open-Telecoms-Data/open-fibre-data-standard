---
name: commit-message
description: Write a git commit message for this repository following the OFDS development handbook's commit message format (`scope: Summary`). Use whenever writing, suggesting or reviewing a commit message, including before running `git commit`.
---

# Commit messages

## The guidance

Read the "Commit messages" section of the OFDS development handbook's contributing page before writing the message, and follow it:

- Local copy: `../standard-development-handbook/docs/standard/contributing.md`, relative to the repository root.
- If that file doesn't exist, use the published page: https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/contributing/#commit-messages

## Notes for this repository

- Files that `python manage.py pre-commit` regenerates travel with the change that caused them and don't change the scope. A schema change plus its regenerated files is still `schema`. But when a change to generator code exists to change a regenerated page, use that page's scope: a `manage.py` change that fixes the relations listed in `docs/reference/data_formats/csv.md` is `reference/data_formats/csv`, not `build`.
- Earlier commits in this repository don't always follow the guidance (for example `manage.py:` or `docs/conf.py:` as scopes). Follow the handbook, not the history.
- If a commit's files fit no single scope, it probably does more than one thing: suggest splitting it. If it can't be split, pick the scope of the most significant change.

## Steps

1. Read the guidance above.
2. Look at the staged changes (`git diff --cached`); if nothing is staged, look at the unstaged changes and say so.
3. Choose the scope from the files changed, as the guidance describes.
4. Write the subject line and check its length against the guidance's limit, scope included.
5. Add a short body only if the *why* isn't clear from the subject, the pull request or a linked issue. Don't overexplain and don't explain the previous state of the code.
6. Show the message to the user. Commit only if the user asked you to.
